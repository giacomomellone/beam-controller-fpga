# beam-controller-fpga
Streaming FPGA beam position measurement and steering control in SystemVerilog

## Development

Enter `nix develop`, run `just setup`, then `just ci`. Use `just check` during development. See [architecture](ARCHITECTURE.md), [contracts](INTERFACES.md) and [verification](VERIFICATION.md).

## Profiler

Run `just integration` to capture `build/sim/dump.vcd` and inspect it in Surfer. Set FRAME_DIR to an absolute path of 4096-byte .raw images for replay. Run `just synth` to extract hierarchy.svg and both synthesis logs under build. Review requires an adjacent optical-hil checkout.

Yosys 0.72 produced 1244 generic cells and mapped to 176 LUT4, 170 TRELLIS_FF, 46 CCU2C, one multiplier, 21 PFUMX and one L6MUX21. These estimates exclude board logic. Cocotb observed 14 clocks from last to valid result, or 560 ns at the simulated 25 MHz. Routed frequency remains unverified.
