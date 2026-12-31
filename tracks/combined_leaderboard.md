# Main Opal-Bench score

[Combined score specification (retrospective for v1.x)](COMBINED_SCORE_SPEC.md) · [Machine-readable leaderboard](combined_leaderboard.json)

Retrospective suite-level index: registered at 13:13 IST on 31 Dec 2026 after all three standalone tracks were scored (standalone tracks were individually preregistered). Point ranks are descriptive across heterogeneous track protocols; the three per-track scores remain the primary result.

**Retrospective suite-level leaderboard (descriptive point ranks; architecture-exposed growth refit)**

| Rank | Entrant | growth-blind | norman-expression | emeraldbay-chem | Combined | Growth protocol |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 1 | Opal v2 | 146.752 | 138.564 | 458.637 | 210.492 | sealed blind |
| 2 | Singles-ridge | 127.593 | 112.943 | 251.036 | 153.511 | sealed blind |
| 3 | Opal v1 | 127.803 | 116.434 | 231.138 | 150.949 | sealed blind |
| 4 | MID | 136.040 | 67.039 | 200.141 | 122.211 | sealed blind |
| 5 | MAX_ABS | 111.128 | 98.558 | 124.399 | 110.861 | sealed blind |
| 6 | ADD | 132.716 | 100.000 | 100.000 | 109.894 | sealed blind |
| 7 | ZERO | 7.288 | 21.613 | 208.307 | 32.014 | sealed blind |

Growth uses `tracks/growth-blind`, an architecture-exposed, gene-disjoint refit evaluation (0 lab overlap, 0 gene overlap, 0 pair-key overlap; all weights refitted from scratch on 96,978 gene-purged pairs, while the four held-out screens belonged to the `clean16` architecture-design pool). Opal v2 uses its 17 bundled open-licence built-in features and carries a legacy growth symmetry discrepancy of 0.0235561 (pre-threshold run vs 1e-10 prospective requirement). Opal v1 uses blind sealed-split refits on all three tracks.

**Historical post-hoc growth reference (unranked)**

| Rank | Entrant | Growth score | norman-expression | emeraldbay-chem | Combined | Historical comparison | Growth protocol |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | --- |
| — | Opal v2 (historical post-hoc growth) | 157.446 | 138.564 | 458.637 | — | 215.485 | historical post-hoc |

Historical reference only: Opal v2 (2.0.0) previously scored 157.446 on post-hoc growth in [89583b1](https://github.com/TheTinyIntelLab/opal-bench/blob/89583b1149e4258bdab9894bb2144e1d645e98e6/leaderboard/LEADERBOARD.md#post-hoc-frontier-round) (removed in [fa6cddc](https://github.com/TheTinyIntelLab/opal-bench/commit/fa6cddc071183d552b891adac506d8ed0f9b8504)), giving a historical comparison of 215.485. That row carries no official combined score or rank.

## Entrants without an eligible combined score

An em dash marks a missing track. Growth uses `tracks/growth-blind`; Norman and EmeraldBay use their sealed headline scores.

| Rank | Entrant | growth-blind | norman-expression | emeraldbay-chem | Combined | Growth protocol |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| — | BLISS_EXPR | — | — | 101.132 | — | — |
| — | CHEMCPA_STYLE | — | — | 244.089 | — | — |
| — | COMBOSC_STYLE | — | — | 236.577 | — | — |
| — | CPA_BIOLORD_CPU | — | 105.415 | — | — | — |
| — | CPA_STYLE | — | — | 361.877 | — | — |
| — | DEEPCE_MULTIDCP_STYLE | — | — | 247.082 | — | — |
| — | FS_LIN5_LAM | 113.822 | — | — | — | sealed blind |
| — | GEARS_LITE_CPU | — | 108.338 | — | — | — |
| — | LOEWE_EXPR | — | — | 232.985 | — | — |
| — | MIN | 124.416 | — | — | — | sealed blind |
| — | PCA_LINEAR_RIDGE | — | 98.539 | — | — | — |
| — | SCLAMBDA_LATENT_CPU | — | 88.112 | — | — | — |
| — | TRAIN_MEAN | 13.586 | 29.199 | — | — | sealed blind |
