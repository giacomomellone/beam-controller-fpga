# Working agreements

The instrument owns raster acceptance, measurement timing and signed correction. Keep board transport and optical modeling in optical-hil.

- Read the affected specification first. Update the contract and its boundary tests together when behavior changes.
- Use names that express intent and units. Derive scales and limits. Separate calculation from I/O. Explain a trade-off or invariant once.
- Make RTL widths, signedness, clock, reset and overflow behavior explicit. Keep the numerical oracle independent of RTL.
- Preserve tolerances and quality gates. Run the relevant checks from the development guide and report failures, missing tools and assumptions.
- Keep one source per contract. Add an SVG only when it clarifies a boundary, geometry or timing. Keep generated reports out of Git.
- Keep commits focused. State the problem, decision and measured evidence in the PR. Link the relevant code and tests. Leave merging to the owner.
