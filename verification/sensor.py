"""PROF-01..03. Observe every clock, including overlapping acquisitions."""

import json
import os
from pathlib import Path

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer
from reference import SIZE, WIDTH, fixed

LATENCY = 14
PERIOD_NS = 40
FULL = 255


class Sensor:
    def __init__(self, dut):
        self.dut = dut
        self.cycle = 0
        self.pending = {}
        self.records = []
        cocotb.start_soon(Clock(dut.clk, PERIOD_NS, unit="ns").start())

    async def tick(self, pixel=None, *, start=False, last=False, reset=False):
        dut = self.dut
        dut.pixel.value = pixel or 0
        dut.valid.value = pixel is not None
        dut.start.value = start
        dut.last.value = last
        dut.reset.value = reset
        if reset:
            self.pending.clear()
        await RisingEdge(dut.clk)
        await Timer(1, unit="ns")
        self.check_output()
        self.cycle += 1

    def check_output(self):
        dut = self.dut
        event = self.pending.pop(self.cycle, None)
        assert int(dut.done.value) == int(event is not None), (
            f"cycle {self.cycle}, expected {event}"
        )
        if event is None:
            return
        expected, source, ending = event
        assert int(dut.good.value) == int(expected is not None), (
            f"validity at cycle {self.cycle}"
        )
        actual = int(dut.x.value)
        assert actual == (expected or 0), (
            f"{source} cycle {self.cycle}: expected {expected}, got {actual} Q6.8"
        )
        if source:
            self.records.append(
                {"frame": source, "x": actual, "cycles": self.cycle - ending}
            )

    async def frame(self, data, source=None):
        assert len(data) == SIZE, source
        expected = fixed(data)
        ending = self.cycle + SIZE - 1
        self.pending[ending + (LATENCY if expected is not None else 0)] = (
            expected,
            source,
            ending,
        )
        for i, pixel in enumerate(data):
            await self.tick(pixel, start=i == 0, last=i == SIZE - 1)

    async def drain(self):
        for _ in range(LATENCY + 1):
            await self.tick()
        assert not self.pending


def spot(*columns):
    image = bytearray(SIZE)
    for column in columns:
        image[SIZE // 2 + column] = FULL
    return image


@cocotb.test()
async def consecutive_positions_and_replay(dut):
    sensor = Sensor(dut)
    await sensor.tick(reset=True)
    for columns in [(31, 32), (35, 36), (27, 28), (0,), (WIDTH - 1,)]:
        await sensor.frame(spot(*columns))
    for value in (1, FULL, 0):
        await sensor.frame(bytes([value]) * SIZE)
    if folder := os.getenv("FRAME_DIR"):
        for path in sorted(Path(folder).glob("*.raw")):
            await sensor.frame(path.read_bytes(), path.name)
    await sensor.drain()
    Path("measurements.json").write_text(json.dumps(sensor.records))


@cocotb.test()
async def malformed_endings_and_mid_frame_reset(dut):
    sensor = Sensor(dut)
    await sensor.tick(reset=True)
    await sensor.tick(FULL, start=True)
    await sensor.tick(reset=True)
    await sensor.tick(FULL, last=True)
    sensor.pending[sensor.cycle] = (None, None, sensor.cycle)
    await sensor.tick(FULL, start=True, last=True)
    for index in range(SIZE):
        if index == SIZE - 1:
            sensor.pending[sensor.cycle] = (None, None, sensor.cycle)
        await sensor.tick(FULL, start=index == 0)
    await sensor.drain()


@cocotb.test()
async def division_survives_short_frame_but_not_reset(dut):
    sensor = Sensor(dut)
    await sensor.tick(reset=True)
    await sensor.frame(spot(21))
    await sensor.tick(FULL, start=True, last=True)
    await sensor.drain()
    await sensor.frame(spot(10))
    await sensor.tick(reset=True)
    await sensor.drain()
    await sensor.frame(spot(7))
    await sensor.drain()
