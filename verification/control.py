"""CTRL-01..03. Commands are signed counts of 1/256 pixel."""

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer
from reference import SCALE, WIDTH

LAST_COLUMN = (WIDTH - 1) * SCALE
CENTER = LAST_COLUMN // 2
LIMIT = 8 * SCALE
STEP = 4 * SCALE
BAND = SCALE // 4


async def sample(dut, position, *, good=True, done=True, reset=False):
    dut.reset.value = reset
    dut.x.value = position
    dut.done.value = done
    dut.good.value = good
    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")
    return dut.command.value.to_signed(), int(dut.fault.value)


@cocotb.test()
async def ideal_actuator_steps(dut):
    cocotb.start_soon(Clock(dut.clk, 40, unit="ns").start())
    for disturbance in (STEP, -STEP):
        command, fault = await sample(dut, 0, reset=True)
        assert (command, fault) == (0, 0)
        for index in range(12):
            error = disturbance - command
            expected = command + error // 2
            command, fault = await sample(dut, CENTER + error)
            assert (command, fault) == (expected, 0), (
                f"step {index}, error {error} counts"
            )
        assert abs(disturbance - command) < BAND


@cocotb.test()
async def limits_rounding_and_fault_recovery(dut):
    cocotb.start_soon(Clock(dut.clk, 40, unit="ns").start())
    assert await sample(dut, 0, reset=True) == (0, 0)
    assert await sample(dut, CENTER - 1) == (-1, 0)
    assert await sample(dut, CENTER + 1) == (-1, 0)
    assert await sample(dut, 0) == (-LIMIT, 0)
    assert await sample(dut, LAST_COLUMN, good=False) == (-LIMIT, 1)
    assert await sample(dut, LAST_COLUMN, done=False) == (-LIMIT, 1)
    assert await sample(dut, LAST_COLUMN) == (CENTER // 2 - LIMIT, 0)
    assert await sample(dut, LAST_COLUMN) == (LIMIT, 0)
    assert await sample(dut, 0, reset=True) == (0, 0)
