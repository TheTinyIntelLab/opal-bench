<!-- SPDX-License-Identifier: GPL-3.0-only -->
# Data card for growth-blind

The locked input is [bench_pairs.csv.gz](../../data/redistributable/bench_pairs.csv.gz), SHA-256 `2328c2efd9be4c4a01fa7946f9616a4201865b63113c735517f7a3f57c017d0c`. Its [locked split](splits.json) has SHA-256 `b9dbb21281c8c4a05b49ca5f6bf9fc96aaac8719a04dc04db41e926f70b8e2cd`. The [preregistration lock](PREREGISTRATION.sha256.json) binds those files and the [track's licence inventory](DATA_LICENSES.md). The repository records the following study or deposit identifiers. It does not supply upstream per-file digests or Git revisions for these screen publications. The shipped single-source fixture hashes are in the [checksum inventory](../../SHA256SUMS.txt).

| Screen | Source record | Recorded licence |
| --- | --- | --- |
| SPIDR25 | Fielden 2025, Nature, PMC12018271, supplementary Table 8 | CC BY 4.0 (`CC-BY-4.0`) |
| CHYMERA20 | Gonatopoulos-Pournatzis 2020, Nature Biotechnology, GEO `GSE144281` | GEO public data. NCBI places no restrictions and the submitters claim none, per the root audit. |
| SLC25 | Wolf 2025, Molecular Systems Biology, PMC12130552, Dataset EV3 | CC BY 4.0 (`CC-BY-4.0`) |
| TANG22, HORLBECK18, DIEHL21, ITO21, NAJM18, PARRISH21, SHEN17, THOMPSON21, WONG16, ZHAO18 | SLKB by Gökbağ et al., NAR 2024, figshare `22902839` / `10.6084/m9.figshare.22902839` | GPL-3.0+ (`GPL-3.0-or-later`) |
| DEDE20 | Dede 2020, Genome Biology, PMC7558751 and figshare `13101142` | Article CC BY 4.0. Deposit CC BY + CC0. |
| HARLE25 | Harle 2025, Genome Biology, PMC12445041, Additional file 1 | CC BY 4.0 (`CC-BY-4.0`) |
| IN4MER24 | Esmaeili Anvar 2024, Nature Communications, PMC11055879, Supplementary Data 6 | CC BY 4.0 (`CC-BY-4.0`) |

The [root source audit](../../DATA_LICENSES.md) records the two comparisons verbatim as follows.

> article **CC BY-NC-ND 4.0**; figshare item says CC BY → conflict, stricter applied

This is the root audit's licence field for KLINGBEIL24, attributed to the Cancer Discovery article (PMC11609825) and AACR figshare `27938723`. Opal-Bench applies CC BY-NC-ND 4.0. The dataset is never shipped and the growth-blind split excludes it.

> CC BY 4.0 (article); CC BY + CC0 (deposit)

This is the root audit's licence field for DEDE20, attributed to the Genome Biology article (PMC7558751) and figshare deposit `13101142`. The root audit records redistribution of the derived fixture.

**Preprocessing.** The [legacy fixture pipeline](../../DATASET_CARD.md#how-the-scores-were-made) describes count or phenotype inputs, CPM normalization, log2 fold changes, centering on controls or singles, and scaling by the floored negative fifth percentile of single-gene effects. Lab-level rows average normalized cell-line effects. `build_splits.py` applies deterministic SHA-256 selection by modality and then purges training pairs containing either held-out gene. The holdout contains SPIDR25, CHYMERA20, SLC25 and TANG22. The split excludes spent BURGOLD25 and SHEN26 and the eight restricted sources. Earlier architecture work used the original clean16 pool, including these four screens.

The [frozen licence inventory](DATA_LICENSES.md) records the Opal v2 priors as DepMap 24Q4 Public (figshare+ `27993248`, CC BY 4.0), STRING v12.0 (CC BY 4.0 with attribution) and Ensembl Compara (open, no restrictions stated). The bundled priors and derived input retain their source terms.
