# Opal-Bench tracks and leaderboards

Each standalone track has its own splits, metrics, and leaderboard.

[Benchmark spec](../BENCHMARK_SPEC.md) ? [Submissions](../SUBMISSIONS.md) ? [Release policy](../VERSIONING.md) ? [Data cards](DATA_CARDS.md) ? [Spent-holdout ledger](SPENT_HOLDOUT_LEDGER.md) ? [Benchmark report](BENCHMARK_REPORT.md) ? [Track rename](TRACK_RENAME.md)

**Track rename, 31 December 2026.** `growth-blind` is now `growth`, and the retired post-hoc growth track whose board is [`leaderboard/LEADERBOARD.md`](../leaderboard/LEADERBOARD.md) is now `growth-legacy`. This is a naming change only: no score, sealed receipt, split or ranking moved. Hash-locked preregistrations, splits and sealed receipts keep their original bytes and still read `growth-blind` and `growth_blind_score`. v2.0.0 and v2.1.0 are published under the old names, and links into those tags keep the names those tags use. [Rename note](TRACK_RENAME.md)

| Track | What it measures | Results and protocol |
| --- | --- | --- |
| `growth` | Architecture-exposed, gene-disjoint sealed refit holdout for double-CRISPR pair growth (0 lab/gene/pair overlap) | [Leaderboard](growth/leaderboard.md), [JSON](growth/leaderboard.json), [track guide](growth/README.md) |
| `growth-legacy` (legacy registered) | Historical 26-method registered growth leaderboard on locked test + SHEN26 | [Registered leaderboard](../leaderboard/LEADERBOARD.md#leaderboard-views), [protocol](../README.md#how-it-works) |
| `norman-expression` | Pair expression on the Norman sealed holdout, including unseen genes | [Leaderboard](norman-expression/leaderboard.md), [JSON](norman-expression/leaderboard.json), [track guide](norman-expression/README.md) |
| `emeraldbay-chem` | Drug-pair expression in unseen cell lines, with separate combination, drug, and dose evaluations | [Leaderboard](emeraldbay-chem/leaderboard.md), [JSON](emeraldbay-chem/leaderboard.json), [track guide](emeraldbay-chem/README.md) |

## Main Opal-Bench score

[Full combined leaderboard](combined_leaderboard.md) · [Combined score specification (retrospective)](COMBINED_SCORE_SPEC.md)

Retrospective suite-level index: registered at 13:13 IST on 31 Dec 2026 after all three standalone tracks were scored (standalone tracks were individually preregistered). Point ranks are descriptive across heterogeneous track protocols; the three per-track scores remain the primary result.

**Retrospective suite-level leaderboard (descriptive point ranks; architecture-exposed growth refit)**

| Rank | Entrant | growth | norman-expression | emeraldbay-chem | Combined | Growth protocol | Qualification |
| ---: | --- | ---: | ---: | ---: | ---: | --- | --- |
| 1 | Singles-ridge | 127.593 | 112.943 | 251.036 | 153.511 | sealed blind | grandfathered_baseline |
| 2 | Opal v1 | 127.803 | 116.434 | 231.138 | 150.949 | sealed blind | grandfathered_baseline |

Growth uses `tracks/growth`, an architecture-exposed, gene-disjoint refit evaluation (0 lab overlap, 0 gene overlap, 0 pair-key overlap; all weights refitted from scratch on 96,978 gene-purged pairs, while the four held-out screens belonged to the `clean16` architecture-design pool). Opal v1 uses blind sealed-split refits on all three tracks.

**Complete entries below the qualification floor**

v2.1 requires the EmeraldBay component to beat ZERO with positive Track A k = 0 Pearson delta correlation. The unranked comparisons retain the same geometric mean. [v2.0.0 combined board](https://github.com/TheTinyIntelLab/opal-bench/blob/v2.0.0/tracks/combined_leaderboard.md)

| Rank | Entrant | growth | norman-expression | emeraldbay-chem | Combined | Unranked comparison | Growth protocol | Qualification |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| — | MID | 136.040 | 67.039 | 200.141 | — | 122.211 | sealed blind | below_emeraldbay_floor |
| — | MAX_ABS | 111.128 | 98.558 | 124.399 | — | 110.861 | sealed blind | below_emeraldbay_floor |
| — | ADD | 132.716 | 100.000 | 100.000 | — | 109.894 | sealed blind | below_emeraldbay_floor |
| — | ZERO | 7.288 | 21.613 | 208.307 | — | 32.014 | sealed blind | below_emeraldbay_floor |

Regenerate and verify the combined board with:

    python tracks/build_combined_leaderboard.py --check
