from pathlib import Path

from cocotb_tools.runner import get_runner

root = Path(__file__).resolve().parents[1]
build = root / "build/sim"
runner = get_runner("verilator")
runner.build(
    sources=sorted((root / "rtl").glob("*.sv")),
    hdl_toplevel="profiler",
    build_dir=build,
    waves=True,
    timescale=("1ns", "1ps"),
)
runner.test(hdl_toplevel="profiler", test_module="sensor", build_dir=build, waves=True)

controller = root / "build/control"
runner.build(
    sources=[root / "rtl/control/integrator.sv"],
    hdl_toplevel="integrator",
    build_dir=controller,
    timescale=("1ns", "1ps"),
)
runner.test(hdl_toplevel="integrator", test_module="control", build_dir=controller)
