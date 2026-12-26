import json
import os
from pathlib import Path

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer
from reference import SIZE, WIDTH, fixed


@cocotb.test()
async def stream(dut):
    cocotb.start_soon(Clock(dut.clk, 40, unit="ns").start())
    due = {}
    cycle = 0
    records = []

    async def step(pixel=0, valid=False, start=False, last=False, reset=False):
        nonlocal cycle
        for port, value in [
            (dut.pixel, pixel),
            (dut.valid, valid),
            (dut.start, start),
            (dut.last, last),
            (dut.reset, reset),
        ]:
            port.value = int(value)
        await RisingEdge(dut.clk)
        await Timer(1, unit="ns")
        assert int(dut.done.value) == int(cycle in due), cycle
        if cycle in due:
            expected, source = due.pop(cycle)
            assert int(dut.good.value) == int(expected is not None)
            actual = int(dut.x.value)
            assert actual == (expected or 0)
            if source:
                records.append(
                    {
                        "frame": source,
                        "x": actual,
                        "cycles": cycle - source_cycle[source],
                    }
                )
        cycle += 1

    source_cycle = {}
    await step(reset=True)
    await step(255, True, True)
    await step(reset=True)
    await step(255, True, last=True)
    due[cycle] = (None, None)
    await step(255, True, True, True)
    for i in range(SIZE):
        if i == SIZE - 1:
            due[cycle] = (None, None)
        await step(255, True, i == 0)
    frames = []
    for column in [31.5, 35.5, 27.5, 0, 63]:
        image = bytearray(SIZE)
        for col in {int(column), round(column + 0.01)}:
            image[32 * WIDTH + col] = 255
        frames.append((None, bytes(image)))
    frames.extend((None, bytes([value]) * SIZE) for value in (1, 255, 0))
    if folder := os.getenv("FRAME_DIR"):
        frames.extend(
            (p.name, p.read_bytes()) for p in sorted(Path(folder).glob("*.raw"))
        )
    for name, data in frames:
        assert len(data) == SIZE
        expected = fixed(data)
        for i, pixel in enumerate(data):
            last = i == SIZE - 1
            if last:
                due[cycle + (14 if expected is not None else 0)] = (expected, name)
                source_cycle[name] = cycle
            await step(pixel, True, i == 0, last)
    for _ in range(15):
        await step()
    assert not due
    Path("measurements.json").write_text(json.dumps(records))
