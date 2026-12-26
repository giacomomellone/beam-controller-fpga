On rising edges, synchronous active-high reset cancels acquisition. valid qualifies pixel[7:0], start and last. Start marks pixel zero, last marks index 4095. Gaps hold state. A new start replaces unfinished data. Ignore stray samples. Early or missing last invalidates the raster.

The one-cycle done pulse qualifies good and x[13:0]. For nonzero complete frames x is floor(256 Σ(column × pixel)/Σpixel), with zero-based columns. Invalid results carry zero.

The raster block exposes combinational sums including the current byte to the downstream register. finish qualifies an attempted completion and complete requires last at index 4095. Reset dominates both. Intensity ≤ 4096 × 255 fits 20 bits. Multiplying that bound by 63 fits 26 bits.
