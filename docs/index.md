# FPGA beam profiler and steering controller

![System context](diagrams/system.svg)

The instrument owns raster acceptance, measurement timing and signed correction. Keep board transport and optical modeling in optical-hil.

The sender supplies row-major pixels. Acquisition tracks the accepted index and accumulates intensity and its horizontal moment. Their ratio cancels uniform changes in brightness. The profiler reports a position only for a complete, illuminated frame.

Start with [acquisition](specifications/acquisition.md) and the [sensor contract](interfaces/sensor.md).

See [how to verify the design](verification.md).

[Development and local documentation](development.md)

[Profiler arithmetic and latency](specifications/profiler.md)

[Feedback law and limits](specifications/controller.md)
