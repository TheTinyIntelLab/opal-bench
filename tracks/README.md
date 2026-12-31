# Opal-Bench tracks and leaderboards

Each standalone track has its own splits, metrics, and leaderboard.

[Benchmark spec](../BENCHMARK_SPEC.md) ? [Submissions](../SUBMISSIONS.md) ? [Release policy](../VERSIONING.md) ? [Data cards](DATA_CARDS.md) ? [Spent-holdout ledger](SPENT_HOLDOUT_LEDGER.md) ? [Benchmark report](BENCHMARK_REPORT.md)

| Track | What it measures | Results and protocol |
| --- | --- | --- |
| `growth-blind` | Fresh 3-way disjoint sealed holdout for double-CRISPR pair growth (0 lab/gene/pair overlap) | [Leaderboard](growth-blind/leaderboard.md), [JSON](growth-blind/leaderboard.json), [track guide](growth-blind/README.md) |
| `growth` (legacy registered) | Historical 26-method registered growth leaderboard on locked test + SHEN26 | [Registered leaderboard](../leaderboard/LEADERBOARD.md#leaderboard-views), [protocol](../README.md#how-it-works) |
| `norman-expression` | Pair expression on the Norman sealed holdout, including unseen genes | [Leaderboard](norman-expression/leaderboard.md), [JSON](norman-expression/leaderboard.json), [track guide](norman-expression/README.md) |
| `emeraldbay-chem` | Drug-pair expression in unseen cell lines, with separate combination, drug, and dose evaluations | [Leaderboard](emeraldbay-chem/leaderboard.md), [JSON](emeraldbay-chem/leaderboard.json), [track guide](emeraldbay-chem/README.md) |

## Main Opal-Bench score

[Full combined leaderboard](combined_leaderboard.md) · [Preregistered score specification](COMBINED_SCORE_SPEC.md)

A blended number can hide a weak track. The three per-track scores remain the primary result.

**Official eligible leaderboard (all three tracks sealed blind)**

| Rank | Entrant | growth-blind | norman-expression | emeraldbay-chem | Combined | Growth protocol |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 1 | Opal v2 | 146.752 | 138.564 | 458.637 | 210.492 | sealed blind |
| 2 | Singles-ridge | 127.593 | 112.943 | 251.036 | 153.511 | sealed blind |
| 3 | Opal v1 | 127.803 | 116.434 | 231.138 | 150.949 | sealed blind |
| 4 | MID | 136.040 | 67.039 | 200.141 | 122.211 | sealed blind |
| 5 | MAX_ABS | 111.128 | 98.558 | 124.399 | 110.861 | sealed blind |
| 6 | ADD | 132.716 | 100.000 | 100.000 | 109.894 | sealed blind |
| 7 | ZERO | 7.288 | 21.613 | 208.307 | 32.014 | sealed blind |

All eligible rows use the fresh 3-way disjoint sealed growth holdout (`tracks/growth-blind`: 0 lab overlap, 0 gene overlap, 0 pair-key overlap; all entrants refitted from scratch on the 96,978-pair gene-purged training set). Opal v2 uses its 17 bundled open-licence built-in features. Opal v1 uses blind sealed-split refits on all three tracks.

**Historical post-hoc growth reference (unranked)**

| Rank | Entrant | growth-blind | norman-expression | emeraldbay-chem | Combined | Historical comparison | Growth protocol |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | --- |
| — | Opal v2 (historical post-hoc growth) | 157.446 | 138.564 | 458.637 | — | 215.485 | historical post-hoc |

Historical reference only: Opal v2 (2.0.0) previously scored 157.446 on post-hoc growth in [89583b1](https://github.com/TheTinyIntelLab/opal-bench/blob/89583b1149e4258bdab9894bb2144e1d645e98e6/leaderboard/LEADERBOARD.md#post-hoc-frontier-round) (removed in [fa6cddc](https://github.com/TheTinyIntelLab/opal-bench/commit/fa6cddc071183d552b891adac506d8ed0f9b8504)), giving a historical comparison of 215.485. That row carries no official combined score or rank.

Run the builder with the historical Git objects available locally. If your checkout is shallow, fetch the repository history before running the combined leaderboard checks.

    python tracks/build_combined_leaderboard.py --check
