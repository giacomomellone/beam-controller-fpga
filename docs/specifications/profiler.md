# Horizontal centroid

Divide the first moment (sum of column × intensity) by the total intensity. Use zero-based columns. Multiplying the numerator by 256 first preserves eight fractional bits.

| ID | Observable requirement |
| --- | --- |
| PROF-01 | For an illuminated frame, return the centroid rounded down to a multiple of 1/256 pixel. |
| PROF-02 | Report exactly once, 14 clocks after the final byte, while accepting the next frame. |
| PROF-03 | Reject invalid or dark frames. Reset cancels division. |

A serial divider tries one bit per clock, from weight 32 pixels down to 1/256. The 14 iterations fit within the next 4096-byte acquisition. The 26-bit moment needs 34 bits after scaling.

See [measurement timing](../interfaces/measurement.md).
