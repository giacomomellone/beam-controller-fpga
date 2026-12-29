# Measurement output

Sample the unsigned 14-bit `x` only when `done` and `good` are high. Divide by 256 to recover pixels. The one-clock `done` pulse qualifies the result.

![Last byte at N, next start at N+1, valid centroid at N+14](../diagrams/measurement.svg)

An idle divider reports a blank or malformed ending immediately with `done=1`, `good=0` and `x=0`. During division a malformed ending is ignored to preserve the outstanding result. A new complete frame cannot finish within the 14 clocks occupied by division.
