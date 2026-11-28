# External comparison amendment 08

Recorded 2026-11-28 at 15:20 IST with zero registered locked attempts. This records two development-only preparation paths. The model roster, tuning grids, budgets, and scoring rules remain the ones already registered.

SLKB will use the original public SQL dump pinned by the deposit checksum, the registered ten studies, the authors' construct annotations, and the start and endpoint replicate counts. The importer uses the count and guide-design tables and ignores the genetic-interaction scores. Entirely missing replicate columns are dropped as in the historical build. Incomplete counts in active replicate columns require review before scoring.

ABBVIE25 will use original integer reads and the published construct, control, and sample mapping. The minimum mean plasmid count is 20, consistent with the registered integer-count rebuild. The historical pipeline used a cutoff of 2 on fractional abundances, so candidate coverage can differ from the legacy table. Record that difference and have the source mapping reviewed before accepting the input. No fractional abundance or fitted phenotype is a substitute for those counts under this path.

Neither path has been run on the full original source. Both have synthetic regression coverage. Independent review and clean development selection remain pending.
