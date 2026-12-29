# Actuator command

On the rising edge after the [profiler result](measurement.md), sample `done`, `good` and `x`. When both flags are set, update signed 16-bit `command` in 1/256 pixel units. The host converts one pixel to +0.25 mrad of pitch.

With `done` low, retain both outputs. With `done` high and `good` low, assert `fault` and retain the command. Synchronous reset clears both outputs. The host owns actuator dynamics. Physical safety interlocks are outside this simulated interface.
