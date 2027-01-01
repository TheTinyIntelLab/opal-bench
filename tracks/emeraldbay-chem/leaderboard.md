# emeraldbay-chem leaderboard

The standalone sealed score is the EmeraldBay component of the [combined leaderboard](../combined_leaderboard.md).

The v2.1 qualification floor requires a sealed score strictly above the unrounded `ZERO` score and positive Track A k = 0 Pearson delta correlation. The table retains descriptive score ranks for all rows. See the [v2.0.0 board](https://github.com/TheTinyIntelLab/opal-bench/blob/v2.0.0/tracks/emeraldbay-chem/leaderboard.md) and [errata](../V2_1_ERRATA.md).

The `Resource scope` column states which measurement scope each row's resource columns carry; the JSON leaderboard repeats it per row as `resource_measurement_scope`. `v2.0.0-track-a` rows carry the frozen v2.0.0 measurements: fit covers Track A, inference covers Track A k = 0, and parameters and gzip bytes describe the first fitted model before adaptation, with the full-scope replay measurements in the [errata](../V2_1_ERRATA.md#emeraldbay-resource-measurements). `full-a-d-process-cpu-v1` rows were scored by the current harness: fit and inference CPU cover Tracks A-D, and parameters and gzip bytes include the adapted state. Compare resources only within one scope.

`CPA_BIOLORD_CPU` and `GEARS_LITE_CPU` each omit 20 learned values from the published parameter count and serialized size below, because one normalization array their `predict` reads was missing from the footprint map. The receipts keep the published figures; the corrected sizes are in the [footprint correction](../V2_1_ERRATA.md#emeraldbay-footprint-undercount).

`EmeraldBay-Chem Score = 100 / geom_mean(Track A MSE / ADD at k = 0, 2, 5, 10)` on the 12 sealed cell lines (1,024 vehicle-selected genes). Higher is better and `ADD` = 100.00.

**ADD is a weak anchor on this track.** Adding two single-drug effects also adds their vehicle noise, so the predict-nothing `ZERO` baseline scores 208.31. Read every score against `ZERO` (208.31) and the strongest frontier baseline `CPA_STYLE` (361.88), not against `ADD` alone.

Track A k = 20 and 50 are N/A: each cell line has only 15–17 exact-dose matched pairs. Tracks B (unseen combination), C (unseen drug) and D (unseen dose) are scored at k = 0 on the sealed cell lines. Ratios are MSE / ADD (lower is better). The k = 0 interval is a 1,000-draw cell-line block bootstrap.

All scores come from the SHA-256-seeded harness (see [the reproducibility fix](records/RESEARCH_RECORD.md#post-confirmation-reproducibility-fix-2026-12-31-ist)). Regenerate this file with `python tracks/emeraldbay-chem/build_leaderboard.py`.

| Rank | Entrant | Sealed score ↑ | DEV score ↑ | A k=0 [95% CI] ↓ | A k=2 ↓ | A k=5 ↓ | A k=10 ↓ | B combo ↓ | C drug ↓ | D dose ↓ | Top-50 DE MSE ↓ | Pearson Δ r ↑ | Cell lines beating ADD (k=0) | Params | Gzip KB | Fit CPU s | Infer ms/pair | Peak RAM MB | Resource scope | v2.1 floor |
| ---: | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 1 | CPA_STYLE | 361.88 | 346.58 | 0.2979 [0.2510, 0.3452] | 0.2847 | 0.2677 | 0.2568 | 0.5743 | 0.6470 | 0.4911 | 0.1375 | 0.5984 | 12/12 | 51,744 | 188.2 | 0.4368 | 0.014 | 322.68 | v2.0.0-track-a | qualified |
| 2 | FS_LIN5_LAM | 267.93 | 267.24 | 0.3765 [0.3435, 0.4093] | 0.3810 | 0.3707 | 0.3650 | 0.4435 | 0.4587 | 0.4127 | 0.2057 | 0.4251 | 12/12 | 7,168 | 30.3 | 2.7656 | 0.113 | 383.13 | full-a-d-process-cpu-v1 | qualified |
| 3 | SINGLES_RIDGE | 251.04 | 243.48 | 0.3942 [0.3681, 0.4216] | 0.4058 | 0.3988 | 0.3947 | 0.4531 | 0.4750 | 0.4116 | 0.1978 | 0.4025 | 12/12 | 3,072 | 11.2 | 0.0504 | 0.011 | 305.57 | v2.0.0-track-a | qualified |
| 4 | DEEPCE_MULTIDCP_STYLE | 247.08 | 220.86 | 0.4243 [0.3402, 0.5082] | 0.4124 | 0.3983 | 0.3849 | 0.8350 | 0.8969 | 0.7079 | 0.0808 | 0.5929 | 12/12 | 61,528 | 221.8 | 0.3996 | 0.019 | 328.02 | v2.0.0-track-a | qualified |
| 5 | CHEMCPA_STYLE | 244.09 | 218.91 | 0.4281 [0.3458, 0.5109] | 0.4173 | 0.4040 | 0.3904 | 0.7126 | 0.7347 | 0.6330 | 0.0904 | 0.5657 | 12/12 | 39,192 | 140.6 | 0.2307 | 0.017 | 320.73 | v2.0.0-track-a | qualified |
| 6 | COMBOSC_STYLE | 236.58 | 213.68 | 0.4428 [0.3616, 0.5229] | 0.4304 | 0.4165 | 0.4022 | 0.7112 | 0.7502 | 0.5811 | 0.1014 | 0.5372 | 12/12 | 35,872 | 130.3 | 0.8974 | 0.013 | 393.85 | v2.0.0-track-a | qualified |
| 7 | LOEWE_EXPR | 232.98 | 241.53 | 0.4328 [0.3945, 0.4776] | 0.4352 | 0.4280 | 0.4209 | 0.4355 | 0.4364 | 0.4314 | 0.2720 | 0.2620 | 12/12 | 2 | 0.0 | 0.0693 | 0.014 | 305.52 | v2.0.0-track-a | qualified |
| 8 | OPAL_V1_EMERALDBAY | 231.14 | 207.03 | 0.4339 [0.3545, 0.5059] | 0.4367 | 0.4343 | 0.4257 | 0.7328 | 0.7981 | 0.7227 | 0.1092 | 0.5404 | 12/12 | 1,864,704 | 6756.0 | 0.1282 | 0.099 | 336.82 | v2.0.0-track-a | qualified |
| 9 | TRAIN_MEAN | 230.17 | 240.32 | 0.4363 [0.3836, 0.4982] | 0.4407 | 0.4318 | 0.4291 | 0.4665 | 0.4701 | 0.4726 | 0.2744 | 0.2713 | 12/12 | 1,024 | 3.7 | 0.0469 | 0.005 | 347.50 | full-a-d-process-cpu-v1 | qualified |
| 10 | PCA_LINEAR_RIDGE | 216.49 | 197.12 | 0.4795 [0.3994, 0.5594] | 0.4702 | 0.4564 | 0.4423 | 0.7671 | 0.8050 | 0.6374 | 0.1174 | 0.5061 | 12/12 | 51,200 | 190.0 | 7.1875 | 0.048 | 396.32 | full-a-d-process-cpu-v1 | qualified |
| 11 | ZERO | 208.31 | 220.35 | 0.4836 [0.4172, 0.5658] | 0.4886 | 0.4781 | 0.4702 | 0.4836 | 0.4836 | 0.4956 | 0.3141 | 0.0000 | 12/12 | 0 | 0.0 | 0.0000 | 0.000 | 298.53 | v2.0.0-track-a | below_emeraldbay_floor |
| 12 | SCLAMBDA_LATENT_CPU | 206.12 | 190.76 | 0.5062 [0.4348, 0.5778] | 0.4946 | 0.4788 | 0.4621 | 0.6953 | 0.7156 | 0.5921 | 0.1405 | 0.4368 | 12/12 | 27,352 | 103.6 | 9.5469 | 0.081 | 396.07 | full-a-d-process-cpu-v1 | below_emeraldbay_floor |
| 13 | MID | 200.14 | 201.72 | 0.5031 [0.4865, 0.5228] | 0.5033 | 0.4994 | 0.4929 | 0.5031 | 0.5031 | 0.5038 | 0.2671 | 0.2665 | 12/12 | 0 | 0.0 | 0.0000 | 0.018 | 294.18 | v2.0.0-track-a | below_emeraldbay_floor |
| 14 | CPA_BIOLORD_CPU | 199.62 | 186.93 | 0.5199 [0.4503, 0.5914] | 0.5104 | 0.4952 | 0.4793 | 0.7027 | 0.7276 | 0.5948 | 0.1497 | 0.4146 | 12/12 | 23,124 | 88.2 | 13.2656 | 0.081 | 396.96 | full-a-d-process-cpu-v1 | below_emeraldbay_floor |
| 15 | GEARS_LITE_CPU | 185.36 | 177.46 | 0.5552 [0.4865, 0.6251] | 0.5475 | 0.5349 | 0.5210 | 0.7720 | 0.8024 | 0.6955 | 0.1611 | 0.4152 | 12/12 | 23,676 | 90.3 | 14.6719 | 0.102 | 397.63 | full-a-d-process-cpu-v1 | below_emeraldbay_floor |
| 16 | MIN | 163.90 | 166.14 | 0.6068 [0.5978, 0.6161] | 0.6090 | 0.6086 | 0.6161 | 0.6068 | 0.6068 | 0.6429 | 0.2729 | 0.2434 | 12/12 | 0 | 0.0 | 0.0000 | 0.005 | 347.29 | full-a-d-process-cpu-v1 | below_emeraldbay_floor |
| 17 | MAX_ABS | 124.40 | 126.11 | 0.8055 [0.7926, 0.8197] | 0.8066 | 0.8024 | 0.8010 | 0.8055 | 0.8055 | 0.8003 | 0.3554 | 0.2405 | 12/12 | 0 | 0.0 | 0.0000 | 0.035 | 304.77 | v2.0.0-track-a | below_emeraldbay_floor |
| 18 | BLISS_EXPR | 101.13 | 100.93 | 0.9911 [0.9738, 1.0069] | 0.9887 | 0.9894 | 0.9860 | 1.0128 | 1.0144 | 0.9489 | 0.4319 | 0.2593 | 8/12 | 1 | 0.0 | 0.0314 | 0.013 | 304.66 | v2.0.0-track-a | below_emeraldbay_floor |
| 19 | ADD | 100.00 | 100.00 | 1.0000 [1.0000, 1.0000] | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.4092 | 0.2665 | 0/12 | 0 | 0.0 | 0.0000 | 0.016 | 304.65 | v2.0.0-track-a | below_emeraldbay_floor |
