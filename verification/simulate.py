from pathlib import Path

from cocotb_tools.runner import get_runner

ROOT = Path(__file__).resolve().parents[1]


def simulate(top, suite, sources, directory, waves=False):
    runner = get_runner("verilator")
    build = ROOT / "build" / directory
    runner.build(
        sources=[ROOT / "rtl" / name for name in sources],
        hdl_toplevel=top,
        build_dir=build,
        waves=waves,
        timescale=("1ns", "1ps"),
    )
    runner.test(hdl_toplevel=top, test_module=suite, build_dir=build, waves=waves)


if __name__ == "__main__":
    simulate("raster", "acquisition", ["raster.sv"], "raster")
    simulate("profiler", "sensor", ["raster.sv", "profiler.sv"], "sim", waves=True)
    simulate("integrator", "control", ["control/integrator.sv"], "control")
