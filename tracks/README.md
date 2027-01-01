# Opal-Bench tracks and leaderboards

## Main Opal-Bench score

[Combined score specification (retrospective)](COMBINED_SCORE_SPEC.md) · [Full combined leaderboard](combined_leaderboard.md) · [Machine-readable leaderboard](combined_leaderboard.json)

**Formula:** `Combined Score = (growth * norman-expression * emeraldbay-chem) ** (1 / 3)` (equally weighted geometric mean of the three sealed blind track indices; higher is better).

Retrospective suite-level index: registered at 13:13 IST on 31 Dec 2026 after all three standalone tracks were scored (standalone tracks were individually preregistered). Point ranks are descriptive across heterogeneous track protocols; the three per-track scores remain the primary result.

**Main Opal-Bench combined leaderboard (all 3-track entrants; descriptive point ranks)**

| Rank | Entrant | growth | norman-expression | emeraldbay-chem | Combined | Growth protocol | Qualification |
| ---: | --- | ---: | ---: | ---: | ---: | --- | --- |
| 1 | Singles-ridge | 127.593 | 112.943 | 251.036 | **153.511** | sealed blind | grandfathered_baseline |
| 2 | Opal v1 | 127.803 | 116.434 | 231.138 | **150.949** | sealed blind | grandfathered_baseline |
| 3 | LOEWE_EXPR | 139.567 | 104.875 | 232.985 | **150.520** | sealed blind | below_prospective_floor |
| 4 | CPA_STYLE | 135.078 | 63.274 | 361.877 | **145.699** | sealed blind | below_prospective_floor |
| 5 | PCA_LINEAR_RIDGE | 126.283 | 98.539 | 216.489 | **139.143** | sealed blind | below_prospective_floor |
| 6 | CPA_BIOLORD_CPU | 125.627 | 105.415 | 199.617 | **138.270** | sealed blind | below_emeraldbay_floor |
| 7 | COMBOSC_STYLE | 127.598 | 86.487 | 236.577 | **137.697** | sealed blind | below_prospective_floor |
| 8 | GEARS_LITE_CPU | 124.633 | 108.338 | 185.362 | **135.772** | sealed blind | below_emeraldbay_floor |
| 9 | SCLAMBDA_LATENT_CPU | 127.604 | 88.112 | 206.122 | **132.335** | sealed blind | below_emeraldbay_floor |
| 10 | FS_LIN5_LAM | 113.822 | 72.214 | 267.930 | **130.104** | sealed blind | below_prospective_floor |
| 11 | MID | 136.040 | 67.039 | 200.141 | **122.211** | sealed blind | below_emeraldbay_floor |
| 12 | MAX_ABS | 111.128 | 98.558 | 124.399 | **110.861** | sealed blind | below_emeraldbay_floor |
| 13 | ADD | 132.716 | 100.000 | 100.000 | **109.894** | sealed blind | below_emeraldbay_floor |
| 14 | BLISS_EXPR | 115.330 | 93.400 | 101.132 | **102.895** | sealed blind | below_emeraldbay_floor |
| 15 | MIN | 124.416 | 36.757 | 163.902 | **90.838** | sealed blind | below_emeraldbay_floor |
| 16 | TRAIN_MEAN | 13.586 | 29.199 | 230.172 | **45.030** | sealed blind | below_prospective_floor |
| 17 | ZERO | 7.288 | 21.613 | 208.307 | **32.014** | sealed blind | below_emeraldbay_floor |

Growth uses `tracks/growth`, an architecture-exposed, gene-disjoint refit evaluation (0 lab overlap, 0 gene overlap, 0 pair-key overlap; all weights refitted from scratch on 96,978 gene-purged pairs, while the four held-out screens belonged to the `clean16` architecture-design pool). Opal v1 uses blind sealed-split refits on all three tracks. The `Qualification` column records each entrant's v2.1 status (v2.1 requires the EmeraldBay component to beat ZERO with positive Track A k = 0 Pearson delta correlation, and prospective entrants to beat zero-shot MID on growth and ADD on all Norman sub-scores).

Cross-track completions were scored on 1 January 2027, after the original sealed scores were public. All three sealed holdouts had already been spent by the original entrants, so these added evaluations are monitoring runs on spent holdouts, not fresh blind confirmations. On growth, the expression-track models are scalar adaptations of the source method: the latent-space models collapse to rank-1 features of the two single-gene growth values, and GEARS_LITE_CPU loses its coexpression graph because the held-out genes are disjoint from training. Each receipt records its adaptation in the spec field. Every score on this board is the measured sealed result, including weak ones.

**Entrants genuinely ineligible for a combined score**

An em dash marks a missing track. These entrants require chemical-structure or multi-cell-line inputs that do not exist on the CRISPR gene-perturbation tracks and are never imputed.

| Rank | Entrant | growth | norman-expression | emeraldbay-chem | Combined | Reason |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| — | CHEMCPA_STYLE | — | — | 244.089 | — | Modality-ineligible (chem-only): requires RDKit small-molecule chemical fingerprints (SMILES) and Hill drug doses, which do not exist on CRISPR gene-perturbation tracks (growth, norman-expression). Zeroing those inputs would collapse it into PCA_LINEAR_RIDGE. |
| — | DEEPCE_MULTIDCP_STYLE | — | — | 247.082 | — | Modality-ineligible (chem-only): requires RDKit small-molecule chemical fingerprints (SMILES) gated against multi-cell-line basal context expression, which do not exist on growth or single-context K562 norman-expression. |

Regenerate and verify the combined board with:

    python tracks/build_combined_leaderboard.py --check

## Standalone tracks

Each standalone track has its own splits, metrics, and leaderboard.

[Benchmark spec](../BENCHMARK_SPEC.md) · [Submissions](../SUBMISSIONS.md) · [Release policy](../VERSIONING.md) · [Data cards](DATA_CARDS.md) · [Spent-holdout ledger](SPENT_HOLDOUT_LEDGER.md) · [Benchmark report](BENCHMARK_REPORT.md) · [Track rename](TRACK_RENAME.md)

**Track rename, 31 December 2026.** `growth-blind` is now `growth`, and the retired post-hoc growth track whose board is [`leaderboard/LEADERBOARD.md`](../leaderboard/LEADERBOARD.md) is now `growth-legacy`. This is a naming change only: no score, sealed receipt, split or ranking moved. Hash-locked preregistrations, splits and sealed receipts keep their original bytes and still read `growth-blind` and `growth_blind_score`. v2.0.0 and v2.1.0 are published under the old names, and links into those tags keep the names those tags use. [Rename note](TRACK_RENAME.md)

| Track | What it measures | Results and protocol |
| --- | --- | --- |
| `growth` | Architecture-exposed, gene-disjoint sealed refit holdout for double-CRISPR pair growth (0 lab/gene/pair overlap) | [Leaderboard](growth/leaderboard.md), [JSON](growth/leaderboard.json), [track guide](growth/README.md) |
| `growth-legacy` (legacy registered) | Historical 26-method registered growth leaderboard on locked test + SHEN26 | [Registered leaderboard](../leaderboard/LEADERBOARD.md#leaderboard-views), [protocol](../README.md#how-it-works) |
| `norman-expression` | Pair expression on the Norman sealed holdout, including unseen genes | [Leaderboard](norman-expression/leaderboard.md), [JSON](norman-expression/leaderboard.json), [track guide](norman-expression/README.md) |
| `emeraldbay-chem` | Drug-pair expression in unseen cell lines, with separate combination, drug, and dose evaluations | [Leaderboard](emeraldbay-chem/leaderboard.md), [JSON](emeraldbay-chem/leaderboard.json), [track guide](emeraldbay-chem/README.md) |

See also: [Benchmark report](BENCHMARK_REPORT.md) · [Data cards](DATA_CARDS.md) · [Spent-holdout ledger](SPENT_HOLDOUT_LEDGER.md) · [v2.1 errata](V2_1_ERRATA.md)
