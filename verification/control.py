import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer


@cocotb.test()
async def corrections(dut):
    cocotb.start_soon(Clock(dut.clk, 40, unit="ns").start())

    async def sample(x, valid=True, reset=False):
        dut.reset.value = int(reset)
        dut.x.value = x
        dut.done.value = 1
        dut.good.value = int(valid)
        await RisingEdge(dut.clk)
        await Timer(1, unit="ns")
        assert int(dut.fault.value) == int(not valid and not reset)
        return dut.command.value.to_signed()

    center = 8064
    for disturbance in (1024, -1024):
        command = await sample(0, reset=True)
        for _ in range(12):
            error = disturbance - command
            result = await sample(center + error)
            assert result == command + error // 2
            command = result
        assert abs(disturbance - command) < 64
    assert await sample(0, False) == command
    assert await sample(0) == -2048
    assert await sample(16128) == 1984
    assert await sample(16128) == 2048
    assert await sample(0, reset=True) == 0
