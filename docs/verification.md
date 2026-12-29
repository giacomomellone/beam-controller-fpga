# Verification

Compare the byte stream with an independent, whole-image calculation. Observe every clock to catch early, duplicate and missing results. Separate synthesis estimates from timing closure. A 40 ns simulated period tests the interface at the 25 MHz target. Only routed timing can establish physical frequency.

## Acquisition

Run `just integration`. The raster tests in `verification/acquisition.py` exercise ACQ-01 through ACQ-03 at full intensity, including a paused stream, replacement start and both malformed endings.

## Profiler

`verification/sensor.py` checks PROF-01 through PROF-03 cycle by cycle. Inspect `build/sim/dump.vcd` after `just integration`. Set FRAME_DIR to an absolute directory of 4096-byte .raw images for replay. Compare each result with the integer oracle and bound truncation independently with the floating reference.
