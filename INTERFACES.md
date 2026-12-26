On rising edges, synchronous active-high reset cancels acquisition. valid qualifies pixel[7:0], start and last. Start marks pixel zero, last marks index 4095. Gaps hold state. A new start replaces unfinished data. Ignore stray samples. Early or missing last invalidates the raster.

The one-cycle done pulse qualifies good and x[13:0]. For nonzero complete frames x is floor(256 Σ(column × pixel)/Σpixel), with zero-based columns. Invalid results carry zero.

The raster block exposes combinational sums including the current byte to the downstream register. finish qualifies an attempted completion and complete requires last at index 4095. Reset dominates both. Intensity ≤ 4096 × 255 fits 20 bits. Multiplying that bound by 63 fits 26 bits.

A subtract-and-shift divider emits good exactly 14 clocks after the final byte. Capture overlaps division. Blank and malformed endings pulse done with good low on the ending edge unless a prior division is in progress. During division malformed attempts are discarded so they cannot overwrite the pending result.

```text
edge       N    N+1   ...  N+14
last       1     0           0
next start 0     1           0
done       0     0           1
```

## Integral controller

At the rising edge with done and good, add half the signed position error from 31.5 pixels, rounding toward negative infinity. Saturate the stored command at ±8 pixels in signed 16-bit Q8. Positive values increase pitch by 0.25 mrad per pixel of correction. The register updates one edge after profiler completion. Bad results hold the command and assert fault until a valid update or reset. Reset clears both. This is a simulation contract. Physical output requires independent safety controls.
