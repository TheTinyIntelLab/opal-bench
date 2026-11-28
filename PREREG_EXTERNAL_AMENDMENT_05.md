# External comparison amendment 05

Recorded 2026-11-28 at 14:00 IST, before the GenePert report and any locked attempt. GenePert's completed selection trials reported about 0.036 CPU seconds per 1,000 queries while recomputing frozen residuals for each draw. Repeating that workload for all 20 draws per positive budget would exceed the report's 600 CPU-second cap.

The report refits the selected model in a fresh worker. After that fit, it stores the frozen embedding residual per queried gene pair and adds each row's target ADD value at prediction time. Each draw still fits the registered correction on its own measured pairs. The cache contains predictions derived from embeddings and fitted training coefficients. Query outcomes never enter it. The report profile includes this repeated-query cache and the full calibration cost. Preserve the completed selection receipts, including the uncached inference measurement. The grid, winner, predictions up to floating-point roundoff, draw counts and resource ceilings stay the same.

This change applies to reporting. The local runner can resume the report from the three existing shipped development receipts. Clean development still performs all three selection trials and locked scoring still requires the reviewed clean cohort.
