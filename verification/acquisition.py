"""ACQ-01..03. Observe the combinational sums before the accepting edge."""

import cocotb
from cocotb.triggers import Timer

WIDTH = 64
PIXELS = WIDTH**2
MAX_BYTE = 255


async def sample(dut, *, start=False, last=False, valid=True, reset=False):
    dut.clk.value = 0
    dut.reset.value = reset
    dut.start.value = start
    dut.last.value = last
    dut.valid.value = valid
    dut.pixel.value = MAX_BYTE
    await Timer(20, unit="ns")
    result = (
        tuple(
            int(signal.value)
            for signal in (dut.finish, dut.complete, dut.intensity, dut.moment)
        )
        if not reset
        else None
    )
    dut.clk.value = 1
    await Timer(20, unit="ns")
    return result


@cocotb.test()
async def full_scale_with_pause_and_restart(dut):
    await sample(dut, reset=True)
    await sample(dut, start=True)
    await sample(dut)
    for index in range(PIXELS):
        if index == WIDTH:
            await sample(dut, valid=False, last=True, start=True)
        end = index == PIXELS - 1
        finish, complete, total, moment = await sample(dut, start=index == 0, last=end)
        assert finish == complete == end, f"unexpected termination at byte {index}"
        assert total == (index + 1) * MAX_BYTE
    assert moment == MAX_BYTE * WIDTH * sum(range(WIDTH))


@cocotb.test()
async def malformed_endings(dut):
    await sample(dut, reset=True)
    assert (await sample(dut, start=True, last=True))[:2] == (1, 0)
    for index in range(PIXELS):
        result = await sample(dut, start=index == 0)
    assert result[:2] == (1, 0)
    assert (await sample(dut, last=True))[:2] == (0, 0)
