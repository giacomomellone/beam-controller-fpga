# Sensor stream

The sender presents signals on the rising edge of `clk`. Synchronous active-high `reset` cancels acquisition even when data is present.

| Input | Meaning |
| --- | --- |
| `valid` | Accept the current byte and flags. Low holds the index. |
| `pixel[7:0]` | Unsigned intensity, left to right then top to bottom. |
| `start` | Accept this byte as index zero, replacing any partial frame. |
| `last` | Required on index 4095 and forbidden earlier. |

Ignore bytes outside a frame until a qualified start. Either kind of end-marker error terminates the current attempt.

![A gap holds the index. The next frame may start immediately after last.](../diagrams/sensor.svg)
