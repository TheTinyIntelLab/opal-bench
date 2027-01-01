# Main Opal-Bench score

[Combined score specification (retrospective)](COMBINED_SCORE_SPEC.md) · [Machine-readable leaderboard](combined_leaderboard.json)

**Formula:** `Combined Score = (growth * norman-expression * emeraldbay-chem) ** (1 / 3)` — the equally weighted geometric mean of the three sealed blind track scores. Higher is better.

**Read the three per-track scores first; they are the primary result.** This suite-level index was registered retrospectively, at 13:13 IST on 31 Dec 2026, after all three tracks had been scored. Each track was preregistered on its own. Ranks here are descriptive, because the track protocols differ.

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

Growth scores come from `tracks/growth`: a gene-disjoint refit with no lab, gene or pair-key overlap, refitting every weight from scratch on 96,978 gene-purged pairs. It stays architecture-exposed, because the four held-out screens came from the `clean16` pool the architecture was designed on. Opal v1 refits blind on all three tracks.

`Qualification` is each entrant's v2.1 status. v2.1 asks the EmeraldBay score to beat ZERO with a positive Track A k = 0 Pearson delta, and prospective entrants to beat zero-shot MID on growth and ADD on every Norman sub-score.

**Cross-track completions are monitoring runs, not fresh blind confirmations.** They were scored on 1 January 2027, after the original sealed scores were public and after every sealed holdout had already been spent. On growth the expression-track models are scalar adaptations of their source method: the latent-space models collapse to rank-1 features of the two single-gene growth values, and GEARS_LITE_CPU loses its coexpression graph because the held-out genes are disjoint from training. Each receipt records its adaptation in the spec field. Every score here is the measured sealed result, weak ones included.

**Entrants genuinely ineligible for a combined score**

An em dash marks a missing track. These entrants require chemical-structure or multi-cell-line inputs that do not exist on the CRISPR gene-perturbation tracks and are never imputed.

| Rank | Entrant | growth | norman-expression | emeraldbay-chem | Combined | Reason |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| — | CHEMCPA_STYLE | — | — | 244.089 | — | Modality-ineligible (chem-only): requires RDKit small-molecule chemical fingerprints (SMILES) and Hill drug doses, which do not exist on CRISPR gene-perturbation tracks (growth, norman-expression). Zeroing those inputs would collapse it into PCA_LINEAR_RIDGE. |
| — | DEEPCE_MULTIDCP_STYLE | — | — | 247.082 | — | Modality-ineligible (chem-only): requires RDKit small-molecule chemical fingerprints (SMILES) gated against multi-cell-line basal context expression, which do not exist on growth or single-context K562 norman-expression. |
