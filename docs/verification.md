# Verification

Compare the byte stream with an independent, whole-image calculation. Observe every clock to catch early, duplicate and missing results. Separate synthesis estimates from timing closure. A 40 ns simulated period tests the interface at the 25 MHz target. Only routed timing can establish physical frequency.

## Acquisition

Run `just integration`. The raster tests in `verification/acquisition.py` exercise ACQ-01 through ACQ-03 at full intensity, including a paused stream, replacement start and both malformed endings.
