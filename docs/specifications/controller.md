# Integral steering

| ID | Observable requirement |
| --- | --- |
| CTRL-01 | Add half the measured error from column 31.5, rounding toward negative infinity in Q8 counts. |
| CTRL-02 | Limit the stored correction to ±8 pixels. |
| CTRL-03 | Hold the command on invalid results. Clear the fault on a valid update or reset. |

At 35.5 pixels, the first update adds 2 pixels of correction. The simulated plant moves toward smaller columns for positive commands. Clamping the stored value prevents further accumulation at the limit.

See the [command contract](../interfaces/command.md).
