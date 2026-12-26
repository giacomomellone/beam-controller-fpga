The instrument owns raster state and arithmetic. The sender owns synchronization and may pause between bytes. A single bright byte at column 12 yields 3072. See INTERFACES.md for recovery.

```mermaid
sequenceDiagram
 Sensor->>Profiler: start + byte
 loop remaining pixels
 Sensor->>Profiler: qualified byte
 end
 Profiler->>Controller: done, good, x
```
