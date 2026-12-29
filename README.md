# FPGA beam profiler and steering controller

Measure the horizontal center of a laser spot from a stream of grayscale pixels. The instrument accumulates two sums as pixels arrive, so it can process the next frame while dividing the previous sums.

![System boundaries and data flow](docs/diagrams/system.svg)

Two equally bright pixels at columns 10 and 11 give **10.5 pixels**. The output encodes that position as 2688, with 256 counts per pixel.

Raster acquisition is simulated. The downstream blocks are design targets. Physical operation is unverified.

[Architecture](docs/index.md) · [Specifications](docs/specifications/acquisition.md) · [Verification](docs/verification.md)

## Get started

```sh
nix develop
just setup
just integration
```

[Development guide](docs/development.md)
