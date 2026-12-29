# Raster acquisition

| ID | Observable requirement |
| --- | --- |
| ACQ-01 | Accept 64 × 64 unsigned 8-bit pixels at one qualified pixel per clock. |
| ACQ-02 | Discard incomplete rasters on reset or replacement. Detect early and missing end markers. |
| ACQ-03 | Accumulate the complete frame without overflow, including the final pixel. |

For a maximum byte of 255, total intensity is bounded by 4096 × 255. Weighting every term by at most 63 gives a conservative moment bound. These sums need 20 and 26 bits respectively.

See the [sensor stream](../interfaces/sensor.md).
