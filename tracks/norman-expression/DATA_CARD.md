<!-- SPDX-License-Identifier: GPL-3.0-only -->
# Data card for norman-expression

The primary input is Norman et al. 2019, *Science*, DOI `10.1126/science.aax4438`, NCBI GEO accession `GSE133344`. The [licence inventory](DATA_LICENSES.md) names the deposited inputs as `GSE133344_filtered_{barcodes,genes,cell_identities,matrix}.*` and records the terms as “Public NCBI GEO open-access research deposition (no restrictive licence; cite Norman et al. 2019)”. The checkout gives no formal SPDX licence for those GEO files, raw per-file SHA-256 list or upstream commit. Use the accession and verify the derived artifact before replay.

| Artifact | Pinned identity and licence |
| --- | --- |
| Derived `norman_log2.npz` | SHA-256 `f67eee81f4cbc58b5f1f7cde68e24e6616c6b54e1b064315ab47ed378ba44c61`. Local only. |
| [Locked split](splits.json) | SHA-256 `b710cd2376b939903d5172c9f1381439368b67887465c8fe66334f28117477d8`. |
| scPerturb v1.1 `NormanWeissman2019_filtered.h5ad` | Zenodo `7278143`, CC BY 4.0 (`CC-BY-4.0`), historical input to Opal v1. The primary GEO build is the benchmark input. |
| Opal v1 reference | `TheTinyIntelLab/opal-norman` v1.0.0, manifest SHA-256 `b7ecce11de745bf3d89807a2dbcf97073512d2d05fb44090ec92310b95d75456`. Weights/references CC BY 4.0, code MIT. |

**Preprocessing.** The [preregistration](PREREGISTRATION.md) fixes normalized population-mean effects, `log2(mean_norm + 1) − log2(control_norm + 1)`, with control median library size 14,048. The [licence inventory](DATA_LICENSES.md) records 80,576 QC-passing K562 CRISPRa cells, 8,019 control cells, 105 single perturbations, 126 pair perturbations and 10,623 eligible Ensembl genes. The preregistration fixes the Opal v1 gene order. The scorer derives per-pair top-20 DE indices from the evaluation outcomes. The frozen checkout contains the split builder and scorer. The raw count-to-array preparation scripts are outside this checkout. `OPAL_NORMAN_DATA` selects the derived file locally. See the [registered hashes](PREREGISTRATION.sha256.json) and [handoff provenance](PROVENANCE.json).

The frozen Opal v1 checkpoint has its own training roster. The historical audit tests that roster against the sealed pairs. Eligibility on this track uses the frozen benchmark row's fit protocol and keeps the single-cell counts and third-party embeddings local.
