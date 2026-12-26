# Opal-Bench leaderboard

[Leaderboard views](#leaderboard-views) · [Machine-readable results](external-results.json) · [Audit](external-audit.json)

CellGemma was built to predict gene expression. Its registered ridge adaptation predicts growth. [Registration and SHA-256](../PREREG_EXTERNAL.sha256.json)

**BURGOLD25 erratum, 2 December 2026 IST.** The registered locked test run on 28 November used three Cas9-negative parental endpoints for HT-29. The corrected Cas9-positive endpoints preserve all 16,940 pair keys and correlate 0.9953 for pair growth and 0.9980 for 444 single-gene growth effects against the historical table. The correction changes BURGOLD25 errors and noise, locked-test scores, and both holdout rankings. The BURGOLD25 noise-to-MID ratio changed from 0.057 to 0.053, and the adapted Overall leader ADD changed from 123.215 to 126.757 points. [Preregistration](../PREREG_EXTERNAL.sha256.json)

<!-- begin generated external comparison -->

## Registered external comparison

26 registered methods, 17 rebuilt development labs, and k = 0, 5, 10, 20, 50 on every main track.

## Leaderboard views

<details>
<summary>Adapted leaderboard and Overall score</summary>

Each method contributes its k-shot MSE / MID on the locked test and retrospective SHEN26 at k = 5, 10, 20 and 50. The eight ratios receive equal weight. Pass all eight evaluations to receive a rank.

`Opal-Bench score = 100 / geometric_mean(the eight MSE / MID ratios)`

Higher is better. A ratio of 1.000 in every cell gives 100 points. The track columns show each holdout's geometric mean across the four budgets. Equal displayed scores share a rank. Development, zero-shot, supplemental and historical results appear in the detailed tables.

Setting aside the calibrated ADD, MIN and MID rules, the top three by overall score are Singles-ridge, NG-MC and UCE-33L-ridge, in that order.

The Overall formula was introduced after the original round and preregistered for the corrected replay. No method pair reached Holm significance on either holdout at any individual budget. [Scoring code](../tools/external_report.py) · [Full-precision scores](external-results.json)

- Locked test. Noise ceiling (replicate MSE / MID, k = 0). 0.132 over 9 of 31 units.
- SHEN26. Noise ceiling (replicate MSE / MID, k = 0). 0.258 over 2 of 2 units.

| Rank | Method | Opal-Bench score ↑ | Locked test MSE / MID ↓ | SHEN26 MSE / MID ↓ | Peak RAM MiB | CPU s |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | ADD | 126.757 | 0.556 | 1.119 | 350.35 | 9.66 |
| 2 | MID | 126.073 | 0.567 | 1.110 | 350.75 | 10.31 |
| 3 | Singles-ridge | 124.783 | 0.571 | 1.125 | 387.49 | 10.36 |
| 4 | NG-MC | 122.732 | 0.579 | 1.147 | 487.06 | 29.69 |
| 5 | UCE-33L-ridge | 122.326 | 0.590 | 1.133 | 509.94 | 20.56 |
| 6 | Opal-v1-API-K562 | 121.444 | 0.611 | 1.110 | 836.21 | 31.47 |
| 7 | MIN | 121.140 | 0.612 | 1.113 | 351.06 | 9.61 |
| 8 | scFoundation-ridge | 120.811 | 0.600 | 1.142 | 510.18 | 19.52 |
| 9 | Geneformer-v2-ridge | 119.463 | 0.618 | 1.134 | 510.18 | 20.67 |
| 10 | FS_LIN5_lam | 118.295 | 0.632 | 1.131 | 350.47 | 9.48 |
| 11 | GeneCompass-ridge | 115.925 | 0.650 | 1.145 | 509.44 | 20.69 |
| 12 | scGPT-pancancer-ridge | 115.412 | 0.649 | 1.157 | 508.79 | 19.95 |
| 13 | scGPT-human-ridge | 115.245 | 0.645 | 1.167 | 510.16 | 19.42 |
| 14 | scPRINT-ridge | 109.539 | 0.705 | 1.183 | 510.15 | 19.55 |
| 15 | scBIG-module-ridge | 108.526 | 0.745 | 1.140 | 461.85 | 16.59 |
| 16 | Geneformer-104M-ridge | 108.010 | 0.744 | 1.152 | 528.39 | 20.80 |
| 17 | ESM2-ridge | 107.145 | 0.714 | 1.221 | 505.91 | 18.95 |
| 18 | scGPT-PCA-ridge | 106.464 | 0.742 | 1.190 | 491.12 | 21.38 |
| 19 | SCimilarity-ridge | 105.828 | 0.751 | 1.189 | 598.80 | 16.75 |
| 20 | AE-Linear | 105.477 | 0.716 | 1.256 | 635.81 | 23.19 |
| 21 | CellGemma-A-token (embedding baseline) | 104.281 | 0.797 | 1.154 | 652.75 | 17.33 |
| 22 | NetProp | 100.062 | 0.999 | 1.000 | 364.56 | 114.72 |
| 23 | GenePT-ridge | 97.000 | 0.796 | 1.335 | 518.05 | 18.69 |
| 24 | DeKegel-RF | 90.622 | 1.025 | 1.188 | 495.46 | 122.45 |
| 25 | GenePert | 78.718 | 1.102 | 1.464 | 887.64 | 483.20 |
| 26 | GEARS-fitness | 66.532 | 1.618 | 1.396 | 925.56 | 61.78 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

Post-hoc entries scored after the locked round are not in this table. See [the post-hoc frontier round](#post-hoc-frontier-round) for their joint ranking.

**Conflict of interest.** The Tiny Intelligence Lab developed Opal-Bench and Opal-v1-API-K562. The team had seen every public track before this round. Outside entrants may have had less access.

The sole researcher completed the locked test attempt under the retrospective protocol. Independent validation was unavailable.

The sole researcher completed the SHEN26 attempt under the retrospective protocol. Independent validation was unavailable.

The [machine-readable report](external-results.json) contains full-precision estimates, method input receipts and the Holm-adjusted p-value for every evaluated method pair.

Point ranks use the displayed three-decimal score. Equal displayed scores share a rank. The Holm-adjusted test uses full-precision paired lab errors. A singleton cohort has no sampling interval.

The 17-lab development comparison uses exact two-sided sign flips as of the 2026-11-29 reporting amendment. This uses the original saved errors and bootstrap intervals.

### Zero-shot leaderboard

This score uses only k = 0 on the locked test and SHEN26, with equal weight for both tracks.

| Rank | Method | Opal-Bench score | Locked test MSE / MID | SHEN26 MSE / MID | Peak RAM MiB | CPU s |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | NetProp | 100.000 | 1.000 | 1.000 | 364.56 | 114.72 |
| 1 | MID | 100.000 | 1.000 | 1.000 | 350.75 | 10.31 |
| 3 | Opal-v1-API-K562 | 96.920 | 1.065 | 1.000 | 836.21 | 31.47 |
| 4 | ADD | 89.351 | 1.135 | 1.104 | 350.35 | 9.66 |
| 5 | NG-MC | 88.329 | 1.140 | 1.124 | 487.06 | 29.69 |
| 6 | MIN | 78.415 | 1.255 | 1.296 | 351.06 | 9.61 |
| 7 | scGPT-PCA-ridge | 78.409 | 1.338 | 1.216 | 491.12 | 21.38 |
| 8 | AE-Linear | 78.120 | 1.350 | 1.214 | 635.81 | 23.19 |
| 9 | Geneformer-104M-ridge | 78.058 | 1.417 | 1.158 | 528.39 | 20.80 |
| 10 | Singles-ridge | 77.409 | 1.586 | 1.052 | 387.49 | 10.36 |
| 11 | SCimilarity-ridge | 76.695 | 1.424 | 1.193 | 598.80 | 16.75 |
| 12 | CellGemma-A-token (embedding baseline) | 76.581 | 1.639 | 1.040 | 652.75 | 17.33 |
| 13 | scBIG-module-ridge | 73.942 | 1.711 | 1.069 | 461.85 | 16.59 |
| 14 | ESM2-ridge | 69.670 | 1.994 | 1.033 | 505.91 | 18.95 |
| 15 | scPRINT-ridge | 69.536 | 2.033 | 1.017 | 510.15 | 19.55 |
| 16 | scGPT-pancancer-ridge | 69.073 | 2.037 | 1.029 | 508.79 | 19.95 |
| 17 | scGPT-human-ridge | 67.883 | 2.064 | 1.051 | 510.16 | 19.42 |
| 18 | Geneformer-v2-ridge | 67.617 | 2.112 | 1.035 | 510.18 | 20.67 |
| 19 | GeneCompass-ridge | 66.828 | 2.146 | 1.043 | 509.44 | 20.69 |
| 20 | GenePT-ridge | 66.415 | 1.992 | 1.138 | 518.05 | 18.69 |
| 21 | UCE-33L-ridge | 66.371 | 2.159 | 1.052 | 509.94 | 20.56 |
| 22 | scFoundation-ridge | 66.027 | 2.166 | 1.059 | 510.18 | 19.52 |
| 23 | GEARS-fitness | 65.530 | 2.061 | 1.130 | 925.56 | 61.78 |
| 24 | DeKegel-RF | 61.112 | 1.899 | 1.410 | 495.46 | 122.45 |
| 25 | GenePert | 56.362 | 1.993 | 1.579 | 887.64 | 483.20 |

## Post-hoc frontier round

This round adds seven CPU adapters (†) and the released Opal-v2 artifact (‡) after the locked round. **It is not preregistered.** All development, locked-test and SHEN26 scoring finished before this round was registered (2026-12-27 01:53 to 03:17 IST, from receipt file times; registration 2026-12-27T03:37:03+05:30). Each adapter's configuration was chosen by the registered three-point leave-one-lab-out development rule and each holdout was scored once at that configuration. The authors had already seen the locked results and the public board when they chose which model families to add. The registered rows above, and their Overall scores, are unchanged. The table below applies the same Overall formula to all entries together. A joint rank does not make a post-hoc row preregistered.

‡ Opal-v2 is the released Opal v2 artifact, scored as a fixed artifact with no three-point selection. Earlier Opal development cycles used the locked-test labs as restricted diagnostics and spent SHEN26 as a holdout. Its locked-test and SHEN26 ratios are therefore not blind holdouts. Its weights train on the 16 open development labs (no DU17 and no restricted lab), development folds refit without the held-out lab, and it is released under GPL-3.0-only. This checkout stores its aggregate receipts only. [Artifact SHA-256](../PREREG_EXTERNAL.sha256.json): `3d6655eabdd0eafcc13e81d57987ec9926770a7fd225faf9859086d5850082c7`.

The receipts come from a separate Linux-6.12.115+-x86_64-with-glibc2.41, Python 3.13.5 host that ran the official worker one model at a time with one CPU thread. They carry no per-run input fingerprints. Resource figures are not comparable with the registered hardware. Every receipt matches the registered MID anchor on every unit, draw and budget.

No joint pair involving a post-hoc entry reached Holm significance on either holdout at any individual budget.

Excluded and not scored: scELMo-ridge (upstream repository declares no licence); State-SE-ridge (non-commercial licence, no open pretrained gene embeddings).

### Joint Overall ranking

| Rank | Method | Status | Opal-Bench score ↑ | Locked test MSE / MID ↓ | SHEN26 MSE / MID ↓ | Registered-board rank |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 1 | Opal-v2 ‡ | post-hoc | 157.446 | 0.472 | 0.855 | — |
| 2 | ADD | registered | 126.757 | 0.556 | 1.119 | 1 |
| 3 | TL-iGeneCombo † | post-hoc | 126.329 | 0.562 | 1.114 | — |
| 4 | TxPert-KG † | post-hoc | 126.091 | 0.565 | 1.113 | — |
| 5 | MID | registered | 126.073 | 0.567 | 1.110 | 2 |
| 6 | Singles-ridge | registered | 124.783 | 0.571 | 1.125 | 3 |
| 7 | NG-MC | registered | 122.732 | 0.579 | 1.147 | 4 |
| 8 | UCE-33L-ridge | registered | 122.326 | 0.590 | 1.133 | 5 |
| 9 | Opal-v1-API-K562 | registered | 121.444 | 0.611 | 1.110 | 6 |
| 10 | MIN | registered | 121.140 | 0.612 | 1.113 | 7 |
| 11 | scFoundation-ridge | registered | 120.811 | 0.600 | 1.142 | 8 |
| 12 | AE-MultiFM-Ridge † | post-hoc | 119.979 | 0.604 | 1.150 | — |
| 13 | Geneformer-v2-ridge | registered | 119.463 | 0.618 | 1.134 | 9 |
| 14 | FS_LIN5_lam | registered | 118.295 | 0.632 | 1.131 | 10 |
| 15 | GeneCompass-ridge | registered | 115.925 | 0.650 | 1.145 | 11 |
| 16 | scGPT-pancancer-ridge | registered | 115.412 | 0.649 | 1.157 | 12 |
| 17 | scGPT-human-ridge | registered | 115.245 | 0.645 | 1.167 | 13 |
| 18 | scPRINT-ridge | registered | 109.539 | 0.705 | 1.183 | 14 |
| 19 | scBIG-module-ridge | registered | 108.526 | 0.745 | 1.140 | 15 |
| 20 | Geneformer-104M-ridge | registered | 108.010 | 0.744 | 1.152 | 16 |
| 21 | ESM2-ridge | registered | 107.145 | 0.714 | 1.221 | 17 |
| 22 | scGPT-PCA-ridge | registered | 106.464 | 0.742 | 1.190 | 18 |
| 23 | SCimilarity-ridge | registered | 105.828 | 0.751 | 1.189 | 19 |
| 24 | AE-Linear | registered | 105.477 | 0.716 | 1.256 | 20 |
| 25 | CellGemma-A-token (embedding baseline) | registered | 104.281 | 0.797 | 1.154 | 21 |
| 26 | ParalogMap-RF † | post-hoc | 102.228 | 0.820 | 1.167 | — |
| 27 | NetProp | registered | 100.062 | 0.999 | 1.000 | 22 |
| 28 | GenePT-ridge | registered | 97.000 | 0.796 | 1.335 | 23 |
| 29 | DeKegel-RF | registered | 90.622 | 1.025 | 1.188 | 24 |
| 30 | scLAMBDA-fitness † | post-hoc | 81.766 | 1.072 | 1.396 | — |
| 31 | GenePert | registered | 78.718 | 1.102 | 1.464 | 25 |
| 32 | GAIN-MLP † | post-hoc | 67.584 | 1.538 | 1.424 | — |
| 33 | GEARS-fitness | registered | 66.532 | 1.618 | 1.396 | 26 |
| 34 | PiLSL-GNN † | post-hoc | 63.471 | 1.792 | 1.385 | — |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

### Joint zero-shot ranking

| Rank | Method | Status | Opal-Bench score | Locked test MSE / MID | SHEN26 MSE / MID |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | TL-iGeneCombo † | post-hoc | 101.986 | 1.056 | 0.910 |
| 2 | Opal-v2 ‡ | post-hoc | 100.960 | 0.999 | 0.982 |
| 3 | NetProp | registered | 100.000 | 1.000 | 1.000 |
| 3 | MID | registered | 100.000 | 1.000 | 1.000 |
| 5 | TxPert-KG † | post-hoc | 97.949 | 1.162 | 0.897 |
| 6 | Opal-v1-API-K562 | registered | 96.920 | 1.065 | 1.000 |
| 7 | ParalogMap-RF † | post-hoc | 92.860 | 1.227 | 0.945 |
| 8 | ADD | registered | 89.351 | 1.135 | 1.104 |
| 9 | NG-MC | registered | 88.329 | 1.140 | 1.124 |
| 10 | MIN | registered | 78.415 | 1.255 | 1.296 |
| 11 | scGPT-PCA-ridge | registered | 78.409 | 1.338 | 1.216 |
| 12 | AE-Linear | registered | 78.120 | 1.350 | 1.214 |
| 13 | Geneformer-104M-ridge | registered | 78.058 | 1.417 | 1.158 |
| 14 | Singles-ridge | registered | 77.409 | 1.586 | 1.052 |
| 15 | SCimilarity-ridge | registered | 76.695 | 1.424 | 1.193 |
| 16 | CellGemma-A-token (embedding baseline) | registered | 76.581 | 1.639 | 1.040 |
| 17 | scBIG-module-ridge | registered | 73.942 | 1.711 | 1.069 |
| 18 | ESM2-ridge | registered | 69.670 | 1.994 | 1.033 |
| 19 | scPRINT-ridge | registered | 69.536 | 2.033 | 1.017 |
| 20 | scGPT-pancancer-ridge | registered | 69.073 | 2.037 | 1.029 |
| 21 | scGPT-human-ridge | registered | 67.883 | 2.064 | 1.051 |
| 22 | Geneformer-v2-ridge | registered | 67.617 | 2.112 | 1.035 |
| 23 | GeneCompass-ridge | registered | 66.828 | 2.146 | 1.043 |
| 24 | AE-MultiFM-Ridge † | post-hoc | 66.768 | 1.613 | 1.391 |
| 25 | GenePT-ridge | registered | 66.415 | 1.992 | 1.138 |
| 26 | UCE-33L-ridge | registered | 66.371 | 2.159 | 1.052 |
| 27 | scFoundation-ridge | registered | 66.027 | 2.166 | 1.059 |
| 28 | GEARS-fitness | registered | 65.530 | 2.061 | 1.130 |
| 29 | GAIN-MLP † | post-hoc | 64.564 | 2.048 | 1.172 |
| 30 | PiLSL-GNN † | post-hoc | 63.004 | 2.245 | 1.122 |
| 31 | DeKegel-RF | registered | 61.112 | 1.899 | 1.410 |
| 32 | scLAMBDA-fitness † | post-hoc | 60.844 | 1.978 | 1.366 |
| 33 | GenePert | registered | 56.362 | 1.993 | 1.579 |

### Post-hoc entries by track and budget

MSE / MID with the joint point rank in parentheses. k > 0 columns use the adapted variant.

| Method | Track | k = 0 | k = 5 | k = 10 | k = 20 | k = 50 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| ParalogMap-RF † | Development | 1.444 (10) | 1.150 (27) | 0.957 (25) | 0.770 (25) | 0.663 (25) |
| ParalogMap-RF † | Locked test | 1.227 (9) | 1.071 (28) | 0.933 (27) | 0.735 (27) | 0.615 (26) |
| ParalogMap-RF † | Retrospective SHEN26 | 0.945 (3) | 1.330 (25) | 1.225 (21) | 1.136 (17) | 1.003 (20) |
| TL-iGeneCombo † | Development | 1.132 (5) | 0.814 (3) | 0.680 (5) | 0.533 (3) | 0.445 (2) |
| TL-iGeneCombo † | Locked test | 1.056 (4) | 0.699 (3) | 0.622 (2) | 0.514 (4) | 0.447 (8) |
| TL-iGeneCombo † | Retrospective SHEN26 | 0.910 (2) | 1.210 (3) | 1.163 (3) | 1.115 (10) | 0.982 (12) |
| GAIN-MLP † | Development | 1.804 (19) | 1.772 (32) | 1.507 (33) | 1.238 (32) | 1.064 (32) |
| GAIN-MLP † | Locked test | 2.048 (26) | 1.963 (32) | 1.731 (32) | 1.383 (32) | 1.190 (32) |
| GAIN-MLP † | Retrospective SHEN26 | 1.172 (25) | 1.638 (33) | 1.495 (33) | 1.364 (32) | 1.231 (33) |
| AE-MultiFM-Ridge † | Development | 1.775 (18) | 0.883 (8) | 0.722 (9) | 0.582 (11) | 0.498 (11) |
| AE-MultiFM-Ridge † | Locked test | 1.613 (16) | 0.744 (7) | 0.674 (10) | 0.560 (14) | 0.474 (12) |
| AE-MultiFM-Ridge † | Retrospective SHEN26 | 1.391 (31) | 1.278 (15) | 1.213 (19) | 1.137 (18) | 0.993 (15) |
| scLAMBDA-fitness † | Development | 1.994 (29) | 1.528 (29) | 1.250 (29) | 1.008 (29) | 0.875 (28) |
| scLAMBDA-fitness † | Locked test | 1.978 (20) | 1.361 (30) | 1.206 (30) | 0.973 (29) | 0.826 (29) |
| scLAMBDA-fitness † | Retrospective SHEN26 | 1.366 (30) | 1.566 (31) | 1.462 (31) | 1.366 (33) | 1.215 (32) |
| TxPert-KG † | Development | 1.301 (7) | 0.817 (4) | 0.676 (4) | 0.534 (4) | 0.457 (4) |
| TxPert-KG † | Locked test | 1.162 (8) | 0.722 (5) | 0.634 (6) | 0.511 (2) | 0.436 (3) |
| TxPert-KG † | Retrospective SHEN26 | 0.897 (1) | 1.221 (6) | 1.175 (7) | 1.106 (6) | 0.967 (4) |
| PiLSL-GNN † | Development | 2.116 (31) | 2.144 (34) | 1.827 (34) | 1.486 (34) | 1.292 (34) |
| PiLSL-GNN † | Locked test | 2.245 (33) | 2.283 (34) | 1.994 (34) | 1.615 (34) | 1.403 (34) |
| PiLSL-GNN † | Retrospective SHEN26 | 1.122 (20) | 1.555 (30) | 1.452 (30) | 1.354 (31) | 1.204 (30) |
| Opal-v2 ‡ | Development | 0.986 (1) | 0.522 (1) | 0.460 (1) | 0.404 (1) | 0.362 (1) |
| Opal-v2 ‡ | Locked test | 0.999 (1) | 0.575 (1) | 0.491 (1) | 0.437 (1) | 0.400 (1) |
| Opal-v2 ‡ | Retrospective SHEN26 | 0.982 (4) | 0.875 (1) | 0.863 (1) | 0.853 (1) | 0.831 (1) |

### Post-hoc development selection and footprint

| Method | Selected config | Fitted + target params | Peak MiB | Train CPU s | CPU s / 1k | Host |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| ParalogMap-RF † | 0 | 10614 + 6 | 448.64 | 22.657 | 0.00019 | Linux-6.12.115+-x86_64-with-glibc2.41 |
| TL-iGeneCombo † | 0 | 51347 + 22 | 463.85 | 4.578 | 0.00068 | Linux-6.12.115+-x86_64-with-glibc2.41 |
| GAIN-MLP † | 1 | 11569 + 6 | 529.63 | 27.349 | 0.00018 | Linux-6.12.115+-x86_64-with-glibc2.41 |
| AE-MultiFM-Ridge † | 2 | 50496 + 6 | 672.75 | 10.969 | 0.00015 | Linux-6.12.115+-x86_64-with-glibc2.41 |
| scLAMBDA-fitness † | 0 | 8941 + 6 | 749.60 | 11.536 | 0.00022 | Linux-6.12.115+-x86_64-with-glibc2.41 |
| TxPert-KG † | 2 | 294 + 6 | 405.55 | 3.693 | 0.00014 | Linux-6.12.115+-x86_64-with-glibc2.41 |
| PiLSL-GNN † | 0 | 3195 + 6 | 457.18 | 16.281 | 0.00016 | Linux-6.12.115+-x86_64-with-glibc2.41 |
| Opal-v2 ‡ | 0 | 36269 + 5 | 2321.22 | 19.492 | 0.00138 | Linux-6.12.115+-x86_64-with-glibc2.41 |

## Registered development and holdout evaluation

<details>
<summary>Development, k = 0 (zero-shot)</summary>

Noise ceiling (replicate MSE / MID). Unavailable for this aggregation.

17 labs, 17 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MID | 1 | 1.000 [1.000, 1.000] |  | 558.13 | 27.03 |
| NetProp | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| Opal-v1-API-K562 | 3 | 1.011 [1.003, 1.022] | Holm p = 1 | 1071.80 | 33.64 |
| MIN | 4 | 1.206 [0.928, 1.617] | Holm p = 1 | 558.55 | 26.67 |
| ADD | 5 | 1.318 [0.968, 1.770] | Holm p = 1 | 557.59 | 26.77 |
| NG-MC | 6 | 1.415 [1.023, 1.923] | Holm p = 1 | 641.63 | 169.44 |
| Geneformer-104M-ridge | 7 | 1.512 [1.095, 2.072] | Holm p = 1 | 686.70 | 44.47 |
| SCimilarity-ridge | 8 | 1.526 [1.111, 2.061] | Holm p = 1 | 750.58 | 34.58 |
| scGPT-PCA-ridge | 9 | 1.570 [1.128, 2.164] | Holm p = 1 | 666.01 | 42.83 |
| CellGemma-A-token (embedding baseline) | 10 | 1.577 [1.332, 1.901] | Holm p = 0.0136871 | 803.91 | 37.48 |
| AE-Linear | 11 | 1.619 [1.168, 2.191] | Holm p = 1 | 791.33 | 67.88 |
| Singles-ridge | 12 | 1.658 [1.199, 2.395] | Holm p = 1 | 559.36 | 25.59 |
| scBIG-module-ridge | 13 | 1.727 [1.236, 2.506] | Holm p = 1 | 632.45 | 25.75 |
| scFoundation-ridge | 14 | 1.821 [1.355, 2.509] | Holm p = 0.490723 | 692.50 | 34.69 |
| GeneCompass-ridge | 15 | 1.831 [1.357, 2.553] | Holm p = 0.486145 | 692.88 | 40.02 |
| UCE-33L-ridge | 16 | 1.837 [1.371, 2.537] | Holm p = 0.355377 | 690.81 | 41.06 |
| GEARS-fitness | 17 | 1.857 [1.272, 2.860] | Holm p = 1 | 1211.15 | 255.48 |
| scGPT-human-ridge | 18 | 1.881 [1.379, 2.644] | Holm p = 0.263 | 691.59 | 42.08 |
| Geneformer-v2-ridge | 19 | 1.892 [1.402, 2.654] | Holm p = 0.161469 | 693.59 | 40.23 |
| scGPT-pancancer-ridge | 20 | 1.895 [1.388, 2.666] | Holm p = 0.26062 | 691.89 | 42.50 |
| ESM2-ridge | 21 | 1.914 [1.413, 2.632] | Holm p = 0.0625916 | 690.54 | 39.58 |
| scPRINT-ridge | 22 | 1.981 [1.413, 2.879] | Holm p = 0.088501 | 691.91 | 33.52 |
| GenePert | 23 | 2.007 [1.337, 2.918] | Holm p = 1 | 2334.18 | 165.45 |
| GenePT-ridge | 24 | 2.139 [1.507, 3.155] | Holm p = 0.0496826 | 714.34 | 39.86 |
| DeKegel-RF | 25 | 2.347 [1.423, 3.824] | Holm p = 1 | 705.08 | 236.80 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Development, k = 5 (adapted)</summary>

Noise ceiling (replicate MSE / MID). Unavailable for this aggregation.

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MID | k-shot | 1 | 0.810 [0.529, 1.139] |  | 558.13 | 27.03 |
| ADD | k-shot | 2 | 0.821 [0.511, 1.194] | Holm p = 1 | 557.59 | 26.77 |
| Opal-v1-API-K562 | k-shot | 3 | 0.831 [0.542, 1.166] | Holm p = 0.208008 | 1071.80 | 33.64 |
| Singles-ridge | k-shot | 4 | 0.878 [0.596, 1.208] | Holm p = 1 | 559.36 | 25.59 |
| MIN | k-shot | 5 | 0.908 [0.637, 1.236] | Holm p = 1 | 558.55 | 26.67 |
| UCE-33L-ridge | k-shot | 6 | 0.930 [0.637, 1.274] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 7 | 0.942 [0.644, 1.284] | Holm p = 1 | 692.50 | 34.69 |
| scBIG-module-ridge | k-shot | 8 | 0.972 [0.675, 1.313] | Holm p = 0.0376282 | 632.45 | 25.75 |
| FS_LIN5_lam | k-shot | 9 | 0.976 [0.670, 1.345] | Holm p = 0.135498 | 558.29 | 26.88 |
| GeneCompass-ridge | k-shot | 10 | 0.977 [0.693, 1.311] | Holm p = 0.441742 | 692.88 | 40.02 |
| Geneformer-v2-ridge | k-shot | 11 | 0.990 [0.684, 1.349] | Holm p = 0.390778 | 693.59 | 40.23 |
| NetProp | k-shot | 12 | 0.999 [0.997, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| NG-MC | k-shot | 13 | 1.003 [0.696, 1.392] | Holm p = 0.371109 | 641.63 | 169.44 |
| scGPT-human-ridge | k-shot | 14 | 1.023 [0.720, 1.386] | Holm p = 0.145264 | 691.59 | 42.08 |
| Geneformer-104M-ridge | k-shot | 15 | 1.027 [0.707, 1.406] | Holm p = 0.00495911 | 686.70 | 44.47 |
| scGPT-pancancer-ridge | k-shot | 16 | 1.031 [0.727, 1.399] | Holm p = 0.463394 | 691.89 | 42.50 |
| SCimilarity-ridge | k-shot | 17 | 1.085 [0.751, 1.483] | Holm p = 0.00961304 | 750.58 | 34.58 |
| scPRINT-ridge | k-shot | 18 | 1.110 [0.792, 1.498] | Holm p = 0.0671844 | 691.91 | 33.52 |
| AE-Linear | k-shot | 19 | 1.116 [0.826, 1.467] | Holm p = 0.0266418 | 791.33 | 67.88 |
| ESM2-ridge | k-shot | 20 | 1.123 [0.793, 1.523] | Holm p = 0.0487061 | 690.54 | 39.58 |
| scGPT-PCA-ridge | k-shot | 21 | 1.127 [0.832, 1.498] | Holm p = 0.0182495 | 666.01 | 42.83 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 1.145 [0.837, 1.541] | Holm p = 0.356216 | 803.91 | 37.48 |
| GenePT-ridge | k-shot | 23 | 1.220 [0.890, 1.622] | Holm p = 0.0453186 | 714.34 | 39.86 |
| GenePert | k-shot | 24 | 1.530 [1.158, 2.030] | Holm p = 0.00961304 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 1.629 [1.128, 2.368] | Holm p = 0.0182495 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.782 [1.297, 2.496] | Holm p = 0.0597382 | 1211.15 | 255.48 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Development, k = 10 (adapted)</summary>

Noise ceiling (replicate MSE / MID). Unavailable for this aggregation.

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.668 [0.420, 0.931] |  | 557.59 | 26.77 |
| MID | k-shot | 2 | 0.674 [0.434, 0.924] | Holm p = 1 | 558.13 | 27.03 |
| Singles-ridge | k-shot | 3 | 0.682 [0.440, 0.936] | Holm p = 1 | 559.36 | 25.59 |
| Opal-v1-API-K562 | k-shot | 4 | 0.693 [0.444, 0.953] | Holm p = 1 | 1071.80 | 33.64 |
| MIN | k-shot | 5 | 0.714 [0.485, 0.963] | Holm p = 1 | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 6 | 0.724 [0.495, 0.969] | Holm p = 1 | 558.29 | 26.88 |
| UCE-33L-ridge | k-shot | 7 | 0.725 [0.485, 0.977] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 8 | 0.738 [0.494, 0.991] | Holm p = 1 | 692.50 | 34.69 |
| scBIG-module-ridge | k-shot | 9 | 0.776 [0.535, 1.035] | Holm p = 0.167267 | 632.45 | 25.75 |
| GeneCompass-ridge | k-shot | 10 | 0.782 [0.540, 1.037] | Holm p = 0.899994 | 692.88 | 40.02 |
| Geneformer-v2-ridge | k-shot | 11 | 0.783 [0.529, 1.049] | Holm p = 0.970016 | 693.59 | 40.23 |
| scGPT-human-ridge | k-shot | 12 | 0.825 [0.588, 1.088] | Holm p = 0.117249 | 691.59 | 42.08 |
| NG-MC | k-shot | 13 | 0.838 [0.601, 1.107] | Holm p = 0.0133209 | 641.63 | 169.44 |
| scGPT-pancancer-ridge | k-shot | 13 | 0.838 [0.586, 1.117] | Holm p = 0.00495911 | 691.89 | 42.50 |
| Geneformer-104M-ridge | k-shot | 15 | 0.849 [0.600, 1.134] | Holm p = 0.0133209 | 686.70 | 44.47 |
| SCimilarity-ridge | k-shot | 16 | 0.892 [0.628, 1.185] | Holm p = 0.0249939 | 750.58 | 34.58 |
| scPRINT-ridge | k-shot | 17 | 0.893 [0.632, 1.188] | Holm p = 0.00973511 | 691.91 | 33.52 |
| AE-Linear | k-shot | 18 | 0.908 [0.676, 1.166] | Holm p = 0.00495911 | 791.33 | 67.88 |
| ESM2-ridge | k-shot | 19 | 0.922 [0.651, 1.230] | Holm p = 0.00973511 | 690.54 | 39.58 |
| scGPT-PCA-ridge | k-shot | 20 | 0.956 [0.727, 1.215] | Holm p = 0.00973511 | 666.01 | 42.83 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.958 [0.729, 1.233] | Holm p = 0.158691 | 803.91 | 37.48 |
| GenePT-ridge | k-shot | 22 | 0.977 [0.700, 1.299] | Holm p = 0.0289459 | 714.34 | 39.86 |
| NetProp | k-shot | 23 | 0.997 [0.994, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| GenePert | k-shot | 24 | 1.256 [0.956, 1.660] | Holm p = 0.00973511 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 1.409 [1.002, 2.040] | Holm p = 0.0505829 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.498 [1.106, 2.087] | Holm p = 0.11377 | 1211.15 | 255.48 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Development, k = 20 (adapted)</summary>

Noise ceiling (replicate MSE / MID). Unavailable for this aggregation.

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MID | k-shot | 1 | 0.532 [0.338, 0.737] |  | 558.13 | 27.03 |
| ADD | k-shot | 2 | 0.536 [0.337, 0.748] | Holm p = 1 | 557.59 | 26.77 |
| MIN | k-shot | 3 | 0.538 [0.345, 0.744] | Holm p = 1 | 558.55 | 26.67 |
| Singles-ridge | k-shot | 4 | 0.541 [0.344, 0.751] | Holm p = 1 | 559.36 | 25.59 |
| FS_LIN5_lam | k-shot | 5 | 0.545 [0.353, 0.752] | Holm p = 1 | 558.29 | 26.88 |
| Opal-v1-API-K562 | k-shot | 6 | 0.549 [0.346, 0.764] | Holm p = 0.15332 | 1071.80 | 33.64 |
| UCE-33L-ridge | k-shot | 7 | 0.575 [0.376, 0.784] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 8 | 0.591 [0.386, 0.808] | Holm p = 0.654221 | 692.50 | 34.69 |
| Geneformer-v2-ridge | k-shot | 9 | 0.621 [0.415, 0.844] | Holm p = 0.480286 | 693.59 | 40.23 |
| scBIG-module-ridge | k-shot | 10 | 0.622 [0.424, 0.831] | Holm p = 0.032959 | 632.45 | 25.75 |
| GeneCompass-ridge | k-shot | 11 | 0.627 [0.435, 0.839] | Holm p = 0.00495911 | 692.88 | 40.02 |
| scGPT-human-ridge | k-shot | 12 | 0.662 [0.465, 0.894] | Holm p = 0.0299377 | 691.59 | 42.08 |
| scGPT-pancancer-ridge | k-shot | 13 | 0.664 [0.459, 0.906] | Holm p = 0.0214233 | 691.89 | 42.50 |
| Geneformer-104M-ridge | k-shot | 14 | 0.676 [0.478, 0.901] | Holm p = 0.0121765 | 686.70 | 44.47 |
| NG-MC | k-shot | 15 | 0.686 [0.493, 0.921] | Holm p = 0.00897217 | 641.63 | 169.44 |
| SCimilarity-ridge | k-shot | 16 | 0.714 [0.494, 0.962] | Holm p = 0.00897217 | 750.58 | 34.58 |
| scPRINT-ridge | k-shot | 17 | 0.723 [0.504, 0.986] | Holm p = 0.00897217 | 691.91 | 33.52 |
| AE-Linear | k-shot | 18 | 0.728 [0.546, 0.939] | Holm p = 0.00495911 | 791.33 | 67.88 |
| ESM2-ridge | k-shot | 19 | 0.747 [0.519, 1.013] | Holm p = 0.00495911 | 690.54 | 39.58 |
| scGPT-PCA-ridge | k-shot | 20 | 0.760 [0.572, 0.978] | Holm p = 0.00897217 | 666.01 | 42.83 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.771 [0.578, 1.010] | Holm p = 0.069809 | 803.91 | 37.48 |
| GenePT-ridge | k-shot | 22 | 0.791 [0.560, 1.070] | Holm p = 0.0214233 | 714.34 | 39.86 |
| NetProp | k-shot | 23 | 0.995 [0.988, 0.999] | Holm p = 0.0157471 | 567.59 | 73.19 |
| GenePert | k-shot | 24 | 1.010 [0.747, 1.359] | Holm p = 0.00495911 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 1.140 [0.797, 1.653] | Holm p = 0.0157471 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.247 [0.871, 1.792] | Holm p = 0.0416565 | 1211.15 | 255.48 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Development, k = 50 (adapted)</summary>

Noise ceiling (replicate MSE / MID). Unavailable for this aggregation.

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.456 [0.286, 0.642] |  | 557.59 | 26.77 |
| Singles-ridge | k-shot | 2 | 0.457 [0.287, 0.643] | Holm p = 1 | 559.36 | 25.59 |
| MID | k-shot | 3 | 0.458 [0.288, 0.643] | Holm p = 1 | 558.13 | 27.03 |
| MIN | k-shot | 4 | 0.461 [0.292, 0.647] | Holm p = 1 | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 5 | 0.463 [0.295, 0.648] | Holm p = 1 | 558.29 | 26.88 |
| Opal-v1-API-K562 | k-shot | 6 | 0.476 [0.299, 0.673] | Holm p = 0.0778198 | 1071.80 | 33.64 |
| UCE-33L-ridge | k-shot | 7 | 0.486 [0.312, 0.671] | Holm p = 0.38858 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 8 | 0.501 [0.320, 0.692] | Holm p = 0.0258789 | 692.50 | 34.69 |
| Geneformer-v2-ridge | k-shot | 9 | 0.531 [0.350, 0.727] | Holm p = 0.180618 | 693.59 | 40.23 |
| scBIG-module-ridge | k-shot | 10 | 0.533 [0.361, 0.717] | Holm p = 0.0183105 | 632.45 | 25.75 |
| GeneCompass-ridge | k-shot | 10 | 0.533 [0.365, 0.715] | Holm p = 0.0414429 | 692.88 | 40.02 |
| scGPT-human-ridge | k-shot | 12 | 0.564 [0.387, 0.765] | Holm p = 0.119843 | 691.59 | 42.08 |
| scGPT-pancancer-ridge | k-shot | 13 | 0.572 [0.389, 0.778] | Holm p = 0.0153809 | 691.89 | 42.50 |
| Geneformer-104M-ridge | k-shot | 14 | 0.588 [0.412, 0.793] | Holm p = 0.0153809 | 686.70 | 44.47 |
| NG-MC | k-shot | 15 | 0.595 [0.421, 0.811] | Holm p = 0.00495911 | 641.63 | 169.44 |
| SCimilarity-ridge | k-shot | 16 | 0.613 [0.423, 0.834] | Holm p = 0.0085144 | 750.58 | 34.58 |
| scPRINT-ridge | k-shot | 17 | 0.622 [0.430, 0.858] | Holm p = 0.00495911 | 691.91 | 33.52 |
| AE-Linear | k-shot | 18 | 0.626 [0.461, 0.815] | Holm p = 0.00495911 | 791.33 | 67.88 |
| ESM2-ridge | k-shot | 19 | 0.631 [0.431, 0.864] | Holm p = 0.00495911 | 690.54 | 39.58 |
| scGPT-PCA-ridge | k-shot | 20 | 0.655 [0.488, 0.850] | Holm p = 0.0085144 | 666.01 | 42.83 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.664 [0.491, 0.878] | Holm p = 0.0456543 | 803.91 | 37.48 |
| GenePT-ridge | k-shot | 22 | 0.672 [0.470, 0.916] | Holm p = 0.0183105 | 714.34 | 39.86 |
| GenePert | k-shot | 23 | 0.889 [0.644, 1.213] | Holm p = 0.00495911 | 2334.18 | 165.45 |
| NetProp | k-shot | 24 | 0.988 [0.973, 0.998] | Holm p = 0.00495911 | 567.59 | 73.19 |
| DeKegel-RF | k-shot | 25 | 1.003 [0.684, 1.468] | Holm p = 0.0183105 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.091 [0.746, 1.587] | Holm p = 0.0315857 | 1211.15 | 255.48 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Locked test, k = 0 (zero-shot)</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.132 over 9 of 31 units.

4 labs, 31 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MID | 1 | 1.000 [1.000, 1.000] |  | 350.75 | 8.98 |
| NetProp | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| Opal-v1-API-K562 | 3 | 1.065 [1.002, 1.191] | Holm p = 1 | 836.21 | 28.92 |
| ADD | 4 | 1.135 [0.594, 1.675] | Holm p = 1 | 350.35 | 8.28 |
| NG-MC | 5 | 1.140 [0.601, 1.679] | Holm p = 1 | 487.06 | 22.77 |
| MIN | 6 | 1.255 [0.779, 2.143] | Holm p = 1 | 351.06 | 8.22 |
| scGPT-PCA-ridge | 7 | 1.338 [0.997, 1.728] | Holm p = 1 | 491.12 | 18.83 |
| AE-Linear | 8 | 1.350 [0.990, 1.715] | Holm p = 1 | 635.81 | 19.78 |
| Geneformer-104M-ridge | 9 | 1.417 [1.110, 1.813] | Holm p = 1 | 528.39 | 18.08 |
| SCimilarity-ridge | 10 | 1.424 [1.155, 1.731] | Holm p = 1 | 598.80 | 14.34 |
| Singles-ridge | 11 | 1.586 [1.062, 2.320] | Holm p = 1 | 387.49 | 8.94 |
| CellGemma-A-token (embedding baseline) | 12 | 1.639 [1.422, 1.984] | Holm p = 1 | 652.75 | 13.98 |
| scBIG-module-ridge | 13 | 1.711 [1.131, 2.586] | Holm p = 1 | 461.85 | 13.89 |
| DeKegel-RF | 14 | 1.899 [1.294, 2.876] | Holm p = 1 | 495.46 | 114.06 |
| GenePT-ridge | 15 | 1.992 [1.389, 3.394] | Holm p = 1 | 518.05 | 16.77 |
| GenePert | 16 | 1.993 [1.251, 3.222] | Holm p = 1 | 887.64 | 249.22 |
| ESM2-ridge | 17 | 1.994 [1.401, 3.339] | Holm p = 1 | 505.91 | 17.05 |
| scPRINT-ridge | 18 | 2.033 [1.430, 3.321] | Holm p = 1 | 510.15 | 17.31 |
| scGPT-pancancer-ridge | 19 | 2.037 [1.470, 3.274] | Holm p = 1 | 508.79 | 17.48 |
| GEARS-fitness | 20 | 2.061 [1.197, 4.307] | Holm p = 1 | 925.56 | 42.97 |
| scGPT-human-ridge | 21 | 2.064 [1.479, 3.384] | Holm p = 1 | 510.16 | 17.02 |
| Geneformer-v2-ridge | 22 | 2.112 [1.501, 3.484] | Holm p = 1 | 510.18 | 18.09 |
| GeneCompass-ridge | 23 | 2.146 [1.510, 3.608] | Holm p = 1 | 509.44 | 18.20 |
| UCE-33L-ridge | 24 | 2.159 [1.526, 3.585] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | 25 | 2.166 [1.518, 3.632] | Holm p = 1 | 510.18 | 17.17 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Locked test, k = 5 (adapted)</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.132 over 9 of 31 units.

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.688 [0.381, 1.131] |  | 350.35 | 8.28 |
| NG-MC | k-shot | 2 | 0.709 [0.384, 1.193] | Holm p = 1 | 487.06 | 22.77 |
| MID | k-shot | 3 | 0.726 [0.391, 1.153] | Holm p = 1 | 350.75 | 8.98 |
| Singles-ridge | k-shot | 4 | 0.754 [0.372, 1.206] | Holm p = 1 | 387.49 | 8.94 |
| Opal-v1-API-K562 | k-shot | 5 | 0.777 [0.400, 1.210] | Holm p = 1 | 836.21 | 28.92 |
| UCE-33L-ridge | k-shot | 6 | 0.785 [0.384, 1.242] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | k-shot | 7 | 0.794 [0.388, 1.259] | Holm p = 1 | 510.18 | 17.17 |
| Geneformer-v2-ridge | k-shot | 8 | 0.812 [0.381, 1.296] | Holm p = 1 | 510.18 | 18.09 |
| scGPT-human-ridge | k-shot | 9 | 0.841 [0.391, 1.337] | Holm p = 1 | 510.16 | 17.02 |
| scGPT-pancancer-ridge | k-shot | 10 | 0.846 [0.390, 1.366] | Holm p = 1 | 508.79 | 17.48 |
| MIN | k-shot | 11 | 0.872 [0.446, 1.380] | Holm p = 1 | 351.06 | 8.22 |
| GeneCompass-ridge | k-shot | 12 | 0.876 [0.410, 1.405] | Holm p = 1 | 509.44 | 18.20 |
| AE-Linear | k-shot | 13 | 0.892 [0.413, 1.478] | Holm p = 1 | 635.81 | 19.78 |
| ESM2-ridge | k-shot | 14 | 0.921 [0.410, 1.508] | Holm p = 1 | 505.91 | 17.05 |
| Geneformer-104M-ridge | k-shot | 15 | 0.928 [0.443, 1.493] | Holm p = 1 | 528.39 | 18.08 |
| scGPT-PCA-ridge | k-shot | 16 | 0.936 [0.455, 1.511] | Holm p = 1 | 491.12 | 18.83 |
| scPRINT-ridge | k-shot | 17 | 0.937 [0.426, 1.537] | Holm p = 1 | 510.15 | 17.31 |
| scBIG-module-ridge | k-shot | 18 | 0.942 [0.421, 1.604] | Holm p = 1 | 461.85 | 13.89 |
| SCimilarity-ridge | k-shot | 19 | 0.944 [0.452, 1.569] | Holm p = 1 | 598.80 | 14.34 |
| FS_LIN5_lam | k-shot | 20 | 0.958 [0.446, 1.567] | Holm p = 1 | 350.47 | 8.17 |
| NetProp | k-shot | 21 | 1.000 [1.000, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 1.013 [0.489, 1.725] | Holm p = 1 | 652.75 | 13.98 |
| GenePT-ridge | k-shot | 23 | 1.035 [0.458, 1.737] | Holm p = 1 | 518.05 | 16.77 |
| DeKegel-RF | k-shot | 24 | 1.256 [0.526, 2.153] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 25 | 1.376 [0.561, 2.763] | Holm p = 1 | 887.64 | 249.22 |
| GEARS-fitness | k-shot | 26 | 2.031 [0.841, 4.412] | Holm p = 1 | 925.56 | 42.97 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Locked test, k = 10 (adapted)</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.132 over 9 of 31 units.

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.622 [0.390, 0.959] |  | 350.35 | 8.28 |
| MID | k-shot | 2 | 0.631 [0.392, 0.962] | Holm p = 1 | 350.75 | 8.98 |
| Singles-ridge | k-shot | 3 | 0.633 [0.385, 0.976] | Holm p = 1 | 387.49 | 8.94 |
| NG-MC | k-shot | 4 | 0.648 [0.397, 1.029] | Holm p = 1 | 487.06 | 22.77 |
| UCE-33L-ridge | k-shot | 5 | 0.653 [0.387, 0.997] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | k-shot | 6 | 0.663 [0.389, 1.000] | Holm p = 1 | 510.18 | 17.17 |
| Opal-v1-API-K562 | k-shot | 7 | 0.679 [0.394, 1.012] | Holm p = 1 | 836.21 | 28.92 |
| Geneformer-v2-ridge | k-shot | 8 | 0.686 [0.390, 1.040] | Holm p = 1 | 510.18 | 18.09 |
| MIN | k-shot | 9 | 0.688 [0.397, 1.031] | Holm p = 1 | 351.06 | 8.22 |
| scGPT-pancancer-ridge | k-shot | 10 | 0.705 [0.379, 1.089] | Holm p = 1 | 508.79 | 17.48 |
| GeneCompass-ridge | k-shot | 11 | 0.720 [0.391, 1.085] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-human-ridge | k-shot | 11 | 0.720 [0.383, 1.087] | Holm p = 1 | 510.16 | 17.02 |
| FS_LIN5_lam | k-shot | 13 | 0.725 [0.391, 1.071] | Holm p = 1 | 350.47 | 8.17 |
| scPRINT-ridge | k-shot | 14 | 0.779 [0.391, 1.182] | Holm p = 1 | 510.15 | 17.31 |
| ESM2-ridge | k-shot | 15 | 0.793 [0.407, 1.184] | Holm p = 1 | 505.91 | 17.05 |
| AE-Linear | k-shot | 16 | 0.798 [0.418, 1.225] | Holm p = 1 | 635.81 | 19.78 |
| scGPT-PCA-ridge | k-shot | 17 | 0.819 [0.430, 1.236] | Holm p = 1 | 491.12 | 18.83 |
| Geneformer-104M-ridge | k-shot | 18 | 0.829 [0.442, 1.239] | Holm p = 1 | 528.39 | 18.08 |
| scBIG-module-ridge | k-shot | 19 | 0.840 [0.434, 1.310] | Holm p = 1 | 461.85 | 13.89 |
| SCimilarity-ridge | k-shot | 20 | 0.846 [0.431, 1.347] | Holm p = 1 | 598.80 | 14.34 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.887 [0.461, 1.434] | Holm p = 1 | 652.75 | 13.98 |
| GenePT-ridge | k-shot | 22 | 0.892 [0.446, 1.380] | Holm p = 1 | 518.05 | 16.77 |
| NetProp | k-shot | 23 | 1.000 [0.999, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| DeKegel-RF | k-shot | 24 | 1.181 [0.533, 1.993] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 25 | 1.227 [0.552, 2.318] | Holm p = 1 | 887.64 | 249.22 |
| GEARS-fitness | k-shot | 26 | 1.815 [0.728, 4.080] | Holm p = 1 | 925.56 | 42.97 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Locked test, k = 20 (adapted)</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.132 over 9 of 31 units.

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| Singles-ridge | k-shot | 1 | 0.512 [0.265, 0.841] |  | 387.49 | 8.94 |
| ADD | k-shot | 2 | 0.515 [0.265, 0.840] | Holm p = 1 | 350.35 | 8.28 |
| MID | k-shot | 3 | 0.516 [0.265, 0.842] | Holm p = 1 | 350.75 | 8.98 |
| FS_LIN5_lam | k-shot | 4 | 0.522 [0.264, 0.853] | Holm p = 1 | 350.47 | 8.17 |
| UCE-33L-ridge | k-shot | 5 | 0.526 [0.266, 0.859] | Holm p = 1 | 509.94 | 17.98 |
| MIN | k-shot | 6 | 0.533 [0.265, 0.865] | Holm p = 1 | 351.06 | 8.22 |
| NG-MC | k-shot | 7 | 0.536 [0.273, 0.894] | Holm p = 1 | 487.06 | 22.77 |
| scFoundation-ridge | k-shot | 8 | 0.537 [0.271, 0.864] | Holm p = 1 | 510.18 | 17.17 |
| Geneformer-v2-ridge | k-shot | 9 | 0.550 [0.266, 0.902] | Holm p = 1 | 510.18 | 18.09 |
| Opal-v1-API-K562 | k-shot | 10 | 0.554 [0.268, 0.890] | Holm p = 1 | 836.21 | 28.92 |
| scGPT-human-ridge | k-shot | 11 | 0.574 [0.265, 0.947] | Holm p = 1 | 510.16 | 17.02 |
| GeneCompass-ridge | k-shot | 11 | 0.574 [0.269, 0.938] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-pancancer-ridge | k-shot | 13 | 0.592 [0.268, 0.979] | Holm p = 1 | 508.79 | 17.48 |
| scPRINT-ridge | k-shot | 14 | 0.621 [0.274, 1.022] | Holm p = 1 | 510.15 | 17.31 |
| ESM2-ridge | k-shot | 15 | 0.641 [0.279, 1.050] | Holm p = 1 | 505.91 | 17.05 |
| AE-Linear | k-shot | 16 | 0.661 [0.299, 1.102] | Holm p = 1 | 635.81 | 19.78 |
| scBIG-module-ridge | k-shot | 17 | 0.676 [0.306, 1.140] | Holm p = 1 | 461.85 | 13.89 |
| SCimilarity-ridge | k-shot | 18 | 0.681 [0.298, 1.173] | Holm p = 1 | 598.80 | 14.34 |
| scGPT-PCA-ridge | k-shot | 19 | 0.683 [0.313, 1.127] | Holm p = 1 | 491.12 | 18.83 |
| Geneformer-104M-ridge | k-shot | 20 | 0.684 [0.302, 1.167] | Holm p = 1 | 528.39 | 18.08 |
| GenePT-ridge | k-shot | 21 | 0.716 [0.306, 1.239] | Holm p = 1 | 518.05 | 16.77 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 0.729 [0.325, 1.303] | Holm p = 1 | 652.75 | 13.98 |
| DeKegel-RF | k-shot | 23 | 0.928 [0.360, 1.677] | Holm p = 1 | 495.46 | 114.06 |
| NetProp | k-shot | 24 | 0.999 [0.999, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| GenePert | k-shot | 25 | 1.030 [0.392, 2.168] | Holm p = 1 | 887.64 | 249.22 |
| GEARS-fitness | k-shot | 26 | 1.457 [0.538, 3.400] | Holm p = 1 | 925.56 | 42.97 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Locked test, k = 50 (adapted)</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.132 over 9 of 31 units.

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.435 [0.212, 0.740] |  | 350.35 | 8.28 |
| Singles-ridge | k-shot | 2 | 0.436 [0.212, 0.741] | Holm p = 1 | 387.49 | 8.94 |
| MID | k-shot | 3 | 0.437 [0.213, 0.742] | Holm p = 1 | 350.75 | 8.98 |
| MIN | k-shot | 4 | 0.440 [0.213, 0.746] | Holm p = 1 | 351.06 | 8.22 |
| FS_LIN5_lam | k-shot | 5 | 0.441 [0.213, 0.747] | Holm p = 1 | 350.47 | 8.17 |
| UCE-33L-ridge | k-shot | 6 | 0.448 [0.213, 0.758] | Holm p = 1 | 509.94 | 17.98 |
| NG-MC | k-shot | 7 | 0.456 [0.218, 0.790] | Holm p = 1 | 487.06 | 22.77 |
| scFoundation-ridge | k-shot | 8 | 0.457 [0.214, 0.767] | Holm p = 1 | 510.18 | 17.17 |
| Geneformer-v2-ridge | k-shot | 9 | 0.475 [0.215, 0.804] | Holm p = 1 | 510.18 | 18.09 |
| Opal-v1-API-K562 | k-shot | 10 | 0.477 [0.217, 0.793] | Holm p = 1 | 836.21 | 28.92 |
| GeneCompass-ridge | k-shot | 11 | 0.491 [0.217, 0.830] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-human-ridge | k-shot | 12 | 0.498 [0.215, 0.847] | Holm p = 1 | 510.16 | 17.02 |
| scGPT-pancancer-ridge | k-shot | 13 | 0.502 [0.217, 0.859] | Holm p = 1 | 508.79 | 17.48 |
| scPRINT-ridge | k-shot | 14 | 0.543 [0.229, 0.913] | Holm p = 1 | 510.15 | 17.31 |
| ESM2-ridge | k-shot | 15 | 0.553 [0.230, 0.928] | Holm p = 1 | 505.91 | 17.05 |
| AE-Linear | k-shot | 16 | 0.557 [0.235, 0.961] | Holm p = 1 | 635.81 | 19.78 |
| scBIG-module-ridge | k-shot | 17 | 0.575 [0.243, 1.006] | Holm p = 1 | 461.85 | 13.89 |
| scGPT-PCA-ridge | k-shot | 18 | 0.577 [0.246, 0.987] | Holm p = 1 | 491.12 | 18.83 |
| Geneformer-104M-ridge | k-shot | 19 | 0.582 [0.244, 1.011] | Holm p = 1 | 528.39 | 18.08 |
| SCimilarity-ridge | k-shot | 20 | 0.584 [0.241, 1.034] | Holm p = 1 | 598.80 | 14.34 |
| GenePT-ridge | k-shot | 21 | 0.608 [0.244, 1.071] | Holm p = 1 | 518.05 | 16.77 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 0.615 [0.260, 1.108] | Holm p = 1 | 652.75 | 13.98 |
| DeKegel-RF | k-shot | 23 | 0.803 [0.290, 1.523] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 24 | 0.848 [0.308, 1.811] | Holm p = 1 | 887.64 | 249.22 |
| NetProp | k-shot | 25 | 0.998 [0.996, 0.999] | Holm p = 1 | 364.56 | 104.00 |
| GEARS-fitness | k-shot | 26 | 1.276 [0.470, 2.896] | Holm p = 1 | 925.56 | 42.97 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Retrospective SHEN26, k = 0 (zero-shot)</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.258 over 2 of 2 units.

1 labs, 2 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MID | 1 | 1.000 [1.000, 1.000] |  | 260.62 | 1.33 |
| NetProp | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 271.36 | 10.72 |
| Opal-v1-API-K562 | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 719.59 | 2.55 |
| scPRINT-ridge | 4 | 1.017 [0.990, 1.045] | Holm p = 1 | 414.61 | 2.23 |
| scGPT-pancancer-ridge | 5 | 1.029 [0.997, 1.062] | Holm p = 1 | 413.54 | 2.47 |
| ESM2-ridge | 6 | 1.033 [0.995, 1.072] | Holm p = 1 | 410.77 | 1.91 |
| Geneformer-v2-ridge | 7 | 1.035 [0.998, 1.074] | Holm p = 1 | 415.00 | 2.58 |
| CellGemma-A-token (embedding baseline) | 8 | 1.040 [1.028, 1.052] | Holm p = 1 | 560.18 | 3.34 |
| GeneCompass-ridge | 9 | 1.043 [1.013, 1.074] | Holm p = 1 | 413.49 | 2.48 |
| scGPT-human-ridge | 10 | 1.051 [1.029, 1.074] | Holm p = 1 | 414.30 | 2.41 |
| UCE-33L-ridge | 11 | 1.052 [1.012, 1.093] | Holm p = 1 | 415.40 | 2.58 |
| Singles-ridge | 11 | 1.052 [1.043, 1.062] | Holm p = 1 | 295.15 | 1.42 |
| scFoundation-ridge | 13 | 1.059 [1.024, 1.096] | Holm p = 1 | 415.68 | 2.34 |
| scBIG-module-ridge | 14 | 1.069 [1.051, 1.088] | Holm p = 1 | 369.09 | 2.70 |
| ADD | 15 | 1.104 [1.041, 1.169] | Holm p = 1 | 258.21 | 1.38 |
| NG-MC | 16 | 1.124 [1.059, 1.193] | Holm p = 1 | 412.61 | 6.92 |
| GEARS-fitness | 17 | 1.130 [1.116, 1.144] | Holm p = 1 | 835.38 | 18.81 |
| GenePT-ridge | 18 | 1.138 [1.123, 1.154] | Holm p = 1 | 425.59 | 1.92 |
| Geneformer-104M-ridge | 19 | 1.158 [1.065, 1.260] | Holm p = 1 | 436.43 | 2.72 |
| SCimilarity-ridge | 20 | 1.193 [1.118, 1.274] | Holm p = 1 | 505.31 | 2.41 |
| AE-Linear | 21 | 1.214 [1.125, 1.310] | Holm p = 1 | 542.74 | 3.41 |
| scGPT-PCA-ridge | 22 | 1.216 [1.110, 1.333] | Holm p = 1 | 398.89 | 2.55 |
| MIN | 23 | 1.296 [1.250, 1.344] | Holm p = 1 | 258.65 | 1.39 |
| DeKegel-RF | 24 | 1.410 [1.283, 1.549] | Holm p = 1 | 402.19 | 8.39 |
| GenePert | 25 | 1.579 [1.426, 1.748] | Holm p = 1 | 795.48 | 233.98 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Retrospective SHEN26, k = 5 (adapted)</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.258 over 2 of 2 units.

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 271.36 | 10.72 |
| MID | k-shot | 2 | 1.219 [1.125, 1.321] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 2 | 1.219 [1.125, 1.321] | Holm p = 1 | 719.59 | 2.55 |
| MIN | k-shot | 4 | 1.236 [1.136, 1.344] | Holm p = 1 | 258.65 | 1.39 |
| ADD | k-shot | 5 | 1.244 [1.149, 1.347] | Holm p = 1 | 258.21 | 1.38 |
| Singles-ridge | k-shot | 6 | 1.251 [1.138, 1.375] | Holm p = 1 | 295.15 | 1.42 |
| scBIG-module-ridge | k-shot | 7 | 1.256 [1.164, 1.356] | Holm p = 1 | 369.09 | 2.70 |
| UCE-33L-ridge | k-shot | 8 | 1.267 [1.141, 1.407] | Holm p = 1 | 415.40 | 2.58 |
| Geneformer-v2-ridge | k-shot | 8 | 1.267 [1.145, 1.403] | Holm p = 1 | 415.00 | 2.58 |
| NG-MC | k-shot | 10 | 1.270 [1.173, 1.375] | Holm p = 1 | 412.61 | 6.92 |
| scFoundation-ridge | k-shot | 11 | 1.271 [1.156, 1.397] | Holm p = 1 | 415.68 | 2.34 |
| FS_LIN5_lam | k-shot | 12 | 1.281 [1.137, 1.444] | Holm p = 1 | 258.07 | 1.31 |
| Geneformer-104M-ridge | k-shot | 13 | 1.284 [1.198, 1.376] | Holm p = 1 | 436.43 | 2.72 |
| GeneCompass-ridge | k-shot | 14 | 1.285 [1.180, 1.399] | Holm p = 1 | 413.49 | 2.48 |
| scGPT-pancancer-ridge | k-shot | 15 | 1.292 [1.172, 1.423] | Holm p = 1 | 413.54 | 2.47 |
| CellGemma-A-token (embedding baseline) | k-shot | 16 | 1.296 [1.236, 1.358] | Holm p = 1 | 560.18 | 3.34 |
| scGPT-human-ridge | k-shot | 17 | 1.309 [1.197, 1.431] | Holm p = 1 | 414.30 | 2.41 |
| DeKegel-RF | k-shot | 18 | 1.321 [1.252, 1.393] | Holm p = 1 | 402.19 | 8.39 |
| scGPT-PCA-ridge | k-shot | 19 | 1.328 [1.260, 1.400] | Holm p = 1 | 398.89 | 2.55 |
| scPRINT-ridge | k-shot | 20 | 1.329 [1.205, 1.466] | Holm p = 1 | 414.61 | 2.23 |
| SCimilarity-ridge | k-shot | 21 | 1.330 [1.243, 1.423] | Holm p = 1 | 505.31 | 2.41 |
| ESM2-ridge | k-shot | 22 | 1.374 [1.241, 1.521] | Holm p = 1 | 410.77 | 1.91 |
| AE-Linear | k-shot | 23 | 1.385 [1.292, 1.485] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 24 | 1.484 [1.365, 1.614] | Holm p = 1 | 425.59 | 1.92 |
| GEARS-fitness | k-shot | 25 | 1.588 [1.533, 1.646] | Holm p = 1 | 835.38 | 18.81 |
| GenePert | k-shot | 26 | 1.688 [1.564, 1.822] | Holm p = 1 | 795.48 | 233.98 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Retrospective SHEN26, k = 10 (adapted)</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.258 over 2 of 2 units.

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 271.36 | 10.72 |
| MID | k-shot | 2 | 1.167 [1.110, 1.226] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 2 | 1.167 [1.110, 1.226] | Holm p = 1 | 719.59 | 2.55 |
| MIN | k-shot | 2 | 1.167 [1.107, 1.230] | Holm p = 1 | 258.65 | 1.39 |
| ADD | k-shot | 5 | 1.177 [1.122, 1.235] | Holm p = 1 | 258.21 | 1.38 |
| FS_LIN5_lam | k-shot | 6 | 1.190 [1.127, 1.257] | Holm p = 1 | 258.07 | 1.31 |
| Singles-ridge | k-shot | 7 | 1.191 [1.132, 1.252] | Holm p = 1 | 295.15 | 1.42 |
| UCE-33L-ridge | k-shot | 8 | 1.198 [1.134, 1.265] | Holm p = 1 | 415.40 | 2.58 |
| Geneformer-v2-ridge | k-shot | 8 | 1.198 [1.138, 1.261] | Holm p = 1 | 415.00 | 2.58 |
| NG-MC | k-shot | 10 | 1.203 [1.150, 1.259] | Holm p = 1 | 412.61 | 6.92 |
| CellGemma-A-token (embedding baseline) | k-shot | 11 | 1.205 [1.189, 1.221] | Holm p = 1 | 560.18 | 3.34 |
| Geneformer-104M-ridge | k-shot | 12 | 1.207 [1.168, 1.246] | Holm p = 1 | 436.43 | 2.72 |
| scBIG-module-ridge | k-shot | 12 | 1.207 [1.155, 1.262] | Holm p = 1 | 369.09 | 2.70 |
| GeneCompass-ridge | k-shot | 14 | 1.212 [1.161, 1.265] | Holm p = 1 | 413.49 | 2.48 |
| scFoundation-ridge | k-shot | 14 | 1.212 [1.148, 1.278] | Holm p = 1 | 415.68 | 2.34 |
| scGPT-pancancer-ridge | k-shot | 16 | 1.217 [1.162, 1.276] | Holm p = 1 | 413.54 | 2.47 |
| scGPT-human-ridge | k-shot | 17 | 1.234 [1.190, 1.278] | Holm p = 1 | 414.30 | 2.41 |
| scGPT-PCA-ridge | k-shot | 18 | 1.239 [1.186, 1.293] | Holm p = 1 | 398.89 | 2.55 |
| DeKegel-RF | k-shot | 19 | 1.241 [1.197, 1.288] | Holm p = 1 | 402.19 | 8.39 |
| SCimilarity-ridge | k-shot | 20 | 1.242 [1.196, 1.290] | Holm p = 1 | 505.31 | 2.41 |
| scPRINT-ridge | k-shot | 21 | 1.247 [1.197, 1.299] | Holm p = 1 | 414.61 | 2.23 |
| ESM2-ridge | k-shot | 22 | 1.280 [1.209, 1.356] | Holm p = 1 | 410.77 | 1.91 |
| AE-Linear | k-shot | 23 | 1.327 [1.280, 1.377] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 24 | 1.426 [1.357, 1.498] | Holm p = 1 | 425.59 | 1.92 |
| GEARS-fitness | k-shot | 25 | 1.471 [1.451, 1.491] | Holm p = 1 | 835.38 | 18.81 |
| GenePert | k-shot | 26 | 1.522 [1.465, 1.581] | Holm p = 1 | 795.48 | 233.98 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Retrospective SHEN26, k = 20 (adapted)</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.258 over 2 of 2 units.

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 271.36 | 10.72 |
| MIN | k-shot | 2 | 1.101 [1.042, 1.164] | Holm p = 1 | 258.65 | 1.39 |
| MID | k-shot | 3 | 1.102 [1.043, 1.165] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 3 | 1.102 [1.043, 1.165] | Holm p = 1 | 719.59 | 2.55 |
| ADD | k-shot | 5 | 1.106 [1.047, 1.168] | Holm p = 1 | 258.21 | 1.38 |
| FS_LIN5_lam | k-shot | 6 | 1.109 [1.039, 1.184] | Holm p = 1 | 258.07 | 1.31 |
| Singles-ridge | k-shot | 7 | 1.110 [1.045, 1.179] | Holm p = 1 | 295.15 | 1.42 |
| UCE-33L-ridge | k-shot | 8 | 1.117 [1.052, 1.186] | Holm p = 1 | 415.40 | 2.58 |
| Geneformer-v2-ridge | k-shot | 9 | 1.118 [1.054, 1.186] | Holm p = 1 | 415.00 | 2.58 |
| GeneCompass-ridge | k-shot | 10 | 1.126 [1.062, 1.193] | Holm p = 1 | 413.49 | 2.48 |
| scFoundation-ridge | k-shot | 11 | 1.127 [1.062, 1.196] | Holm p = 1 | 415.68 | 2.34 |
| scBIG-module-ridge | k-shot | 12 | 1.130 [1.074, 1.189] | Holm p = 1 | 369.09 | 2.70 |
| CellGemma-A-token (embedding baseline) | k-shot | 13 | 1.131 [1.082, 1.181] | Holm p = 1 | 560.18 | 3.34 |
| NG-MC | k-shot | 14 | 1.140 [1.076, 1.207] | Holm p = 1 | 412.61 | 6.92 |
| Geneformer-104M-ridge | k-shot | 15 | 1.142 [1.095, 1.192] | Holm p = 1 | 436.43 | 2.72 |
| scGPT-pancancer-ridge | k-shot | 16 | 1.145 [1.088, 1.204] | Holm p = 1 | 413.54 | 2.47 |
| scGPT-human-ridge | k-shot | 17 | 1.147 [1.098, 1.198] | Holm p = 1 | 414.30 | 2.41 |
| scPRINT-ridge | k-shot | 18 | 1.163 [1.115, 1.212] | Holm p = 1 | 414.61 | 2.23 |
| SCimilarity-ridge | k-shot | 19 | 1.171 [1.119, 1.225] | Holm p = 1 | 505.31 | 2.41 |
| DeKegel-RF | k-shot | 20 | 1.172 [1.120, 1.227] | Holm p = 1 | 402.19 | 8.39 |
| scGPT-PCA-ridge | k-shot | 21 | 1.180 [1.136, 1.225] | Holm p = 1 | 398.89 | 2.55 |
| ESM2-ridge | k-shot | 22 | 1.201 [1.135, 1.271] | Holm p = 1 | 410.77 | 1.91 |
| AE-Linear | k-shot | 23 | 1.242 [1.207, 1.278] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 24 | 1.307 [1.262, 1.354] | Holm p = 1 | 425.59 | 1.92 |
| GEARS-fitness | k-shot | 25 | 1.343 [1.338, 1.347] | Holm p = 1 | 835.38 | 18.81 |
| GenePert | k-shot | 26 | 1.429 [1.402, 1.457] | Holm p = 1 | 795.48 | 233.98 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Retrospective SHEN26, k = 50 (adapted)</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.258 over 2 of 2 units.

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MIN | k-shot | 1 | 0.966 [0.934, 0.998] |  | 258.65 | 1.39 |
| FS_LIN5_lam | k-shot | 1 | 0.966 [0.933, 0.999] | Holm p = 1 | 258.07 | 1.31 |
| MID | k-shot | 3 | 0.967 [0.936, 0.998] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 3 | 0.967 [0.936, 0.998] | Holm p = 1 | 719.59 | 2.55 |
| Singles-ridge | k-shot | 5 | 0.968 [0.937, 0.999] | Holm p = 1 | 295.15 | 1.42 |
| ADD | k-shot | 5 | 0.968 [0.938, 0.999] | Holm p = 1 | 258.21 | 1.38 |
| UCE-33L-ridge | k-shot | 7 | 0.973 [0.939, 1.008] | Holm p = 1 | 415.40 | 2.58 |
| Geneformer-v2-ridge | k-shot | 8 | 0.975 [0.939, 1.013] | Holm p = 1 | 415.00 | 2.58 |
| scFoundation-ridge | k-shot | 9 | 0.981 [0.952, 1.012] | Holm p = 1 | 415.68 | 2.34 |
| GeneCompass-ridge | k-shot | 10 | 0.982 [0.952, 1.013] | Holm p = 1 | 413.49 | 2.48 |
| scBIG-module-ridge | k-shot | 11 | 0.986 [0.955, 1.017] | Holm p = 1 | 369.09 | 2.70 |
| NG-MC | k-shot | 12 | 0.993 [0.958, 1.029] | Holm p = 1 | 412.61 | 6.92 |
| Geneformer-104M-ridge | k-shot | 13 | 0.996 [0.975, 1.019] | Holm p = 1 | 436.43 | 2.72 |
| scGPT-pancancer-ridge | k-shot | 14 | 0.997 [0.967, 1.027] | Holm p = 1 | 413.54 | 2.47 |
| NetProp | k-shot | 15 | 0.999 [0.999, 1.000] | Holm p = 1 | 271.36 | 10.72 |
| scGPT-human-ridge | k-shot | 16 | 1.003 [0.979, 1.027] | Holm p = 1 | 414.30 | 2.41 |
| CellGemma-A-token (embedding baseline) | k-shot | 17 | 1.006 [0.976, 1.037] | Holm p = 1 | 560.18 | 3.34 |
| scPRINT-ridge | k-shot | 18 | 1.016 [0.992, 1.041] | Holm p = 1 | 414.61 | 2.23 |
| scGPT-PCA-ridge | k-shot | 19 | 1.032 [1.011, 1.054] | Holm p = 1 | 398.89 | 2.55 |
| SCimilarity-ridge | k-shot | 20 | 1.035 [0.998, 1.073] | Holm p = 1 | 505.31 | 2.41 |
| DeKegel-RF | k-shot | 20 | 1.035 [1.015, 1.055] | Holm p = 1 | 402.19 | 8.39 |
| ESM2-ridge | k-shot | 22 | 1.051 [1.012, 1.092] | Holm p = 1 | 410.77 | 1.91 |
| AE-Linear | k-shot | 23 | 1.090 [1.076, 1.103] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 24 | 1.149 [1.118, 1.181] | Holm p = 1 | 425.59 | 1.92 |
| GEARS-fitness | k-shot | 25 | 1.212 [1.205, 1.218] | Holm p = 1 | 835.38 | 18.81 |
| GenePert | k-shot | 26 | 1.252 [1.252, 1.253] | Holm p = 1 | 795.48 | 233.98 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

## Technology and variance

SHEN26 and all four locked-test labs use Cas9 knockouts, including paired Cas9. Those holdouts cannot establish performance on CRISPRi, Cas12a or CHyMErA.

Pair variance uses independently rebuilt development lines and omits the target lab for development folds. The unknown stratum covers pairs seen in fewer than two reference lines. Resource figures measure the whole replay for each method and track.

| Technology | Labs |
| --- | --- |
| CRISPRi | DU17 (restricted), HORLBECK18, SPIDR25 |
| Cas9 | BURGOLD25, DIEHL21, HARLE25, ITO21, PARRISH21, SHEN17, SHEN26, SLC25, TANG22, THOMPSON21, WONG16, ZHAO18 |
| paired Cas9 | HAN17 (restricted), KLINGBEIL24 (restricted), NAJM18, SCHEMATIC25 (restricted) |
| Cas12a | ABBVIE25 (restricted), DEDE20, IN4MER24 |
| CHyMErA | CHYMERA20 |
| unverified | PARPI25 (restricted) |

<details>
<summary>Knockout and CRISPRi by track and budget</summary>

#### Development, k = 0, CRISPRi

3 labs, 3 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MIN | 1 | 0.678 [0.485, 0.898] |  | 558.55 | 26.67 |
| MID | 2 | 1.000 [1.000, 1.000] | Holm p = 1 | 558.13 | 27.03 |
| NetProp | 2 | 1.000 [1.000, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| Opal-v1-API-K562 | 4 | 1.009 [0.999, 1.027] | Holm p = 1 | 1071.80 | 33.64 |
| GEARS-fitness | 5 | 2.385 [1.197, 5.439] | Holm p = 1 | 1211.15 | 255.48 |
| CellGemma-A-token (embedding baseline) | 6 | 2.537 [2.085, 3.423] | Holm p = 1 | 803.91 | 37.48 |
| Singles-ridge | 7 | 2.761 [1.448, 4.341] | Holm p = 1 | 559.36 | 25.59 |
| scBIG-module-ridge | 8 | 2.928 [1.529, 4.362] | Holm p = 1 | 632.45 | 25.75 |
| NG-MC | 9 | 3.246 [2.384, 5.824] | Holm p = 1 | 641.63 | 169.44 |
| ADD | 10 | 3.336 [2.441, 5.930] | Holm p = 1 | 557.59 | 26.77 |
| AE-Linear | 11 | 3.585 [2.620, 6.049] | Holm p = 1 | 791.33 | 67.88 |
| SCimilarity-ridge | 12 | 3.679 [2.509, 7.048] | Holm p = 1 | 750.58 | 34.58 |
| UCE-33L-ridge | 13 | 3.719 [2.117, 6.217] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | 14 | 3.722 [2.102, 6.100] | Holm p = 1 | 692.50 | 34.69 |
| GeneCompass-ridge | 15 | 3.810 [2.111, 6.534] | Holm p = 1 | 692.88 | 40.02 |
| Geneformer-v2-ridge | 16 | 3.880 [2.142, 6.631] | Holm p = 1 | 693.59 | 40.23 |
| Geneformer-104M-ridge | 17 | 3.915 [2.637, 7.708] | Holm p = 1 | 686.70 | 44.47 |
| scGPT-human-ridge | 18 | 3.936 [2.111, 6.619] | Holm p = 1 | 691.59 | 42.08 |
| scGPT-PCA-ridge | 19 | 3.984 [2.725, 8.090] | Holm p = 1 | 666.01 | 42.83 |
| scGPT-pancancer-ridge | 20 | 3.997 [2.099, 6.640] | Holm p = 1 | 691.89 | 42.50 |
| GenePert | 21 | 4.555 [2.521, 8.866] | Holm p = 1 | 2334.18 | 165.45 |
| ESM2-ridge | 22 | 4.571 [2.179, 7.145] | Holm p = 1 | 690.54 | 39.58 |
| scPRINT-ridge | 23 | 4.789 [2.195, 8.286] | Holm p = 1 | 691.91 | 33.52 |
| GenePT-ridge | 24 | 5.782 [2.253, 9.672] | Holm p = 1 | 714.34 | 39.86 |
| DeKegel-RF | 25 | 6.380 [2.706, 11.526] | Holm p = 1 | 705.08 | 236.80 |

#### Development, k = 0, Knockout

14 labs, 14 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MID | 1 | 1.000 [1.000, 1.000] |  | 558.13 | 27.03 |
| NetProp | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| Opal-v1-API-K562 | 3 | 1.012 [1.003, 1.025] | Holm p = 1 | 1071.80 | 33.64 |
| ADD | 4 | 1.080 [0.806, 1.377] | Holm p = 1 | 557.59 | 26.77 |
| NG-MC | 5 | 1.184 [0.851, 1.585] | Holm p = 1 | 641.63 | 169.44 |
| Geneformer-104M-ridge | 6 | 1.233 [0.908, 1.555] | Holm p = 1 | 686.70 | 44.47 |
| SCimilarity-ridge | 7 | 1.264 [0.924, 1.605] | Holm p = 1 | 750.58 | 34.58 |
| scGPT-PCA-ridge | 8 | 1.286 [0.934, 1.662] | Holm p = 1 | 666.01 | 42.83 |
| MIN | 9 | 1.365 [1.021, 1.868] | Holm p = 1 | 558.55 | 26.67 |
| AE-Linear | 10 | 1.366 [0.976, 1.828] | Holm p = 1 | 791.33 | 67.88 |
| CellGemma-A-token (embedding baseline) | 11 | 1.424 [1.206, 1.693] | Holm p = 0.109497 | 803.91 | 37.48 |
| Singles-ridge | 12 | 1.487 [1.057, 2.204] | Holm p = 1 | 559.36 | 25.59 |
| scBIG-module-ridge | 13 | 1.542 [1.090, 2.275] | Holm p = 1 | 632.45 | 25.75 |
| scFoundation-ridge | 14 | 1.563 [1.154, 2.174] | Holm p = 1 | 692.50 | 34.69 |
| GeneCompass-ridge | 15 | 1.565 [1.152, 2.191] | Holm p = 1 | 692.88 | 40.02 |
| UCE-33L-ridge | 16 | 1.579 [1.167, 2.193] | Holm p = 1 | 690.81 | 41.06 |
| ESM2-ridge | 17 | 1.588 [1.215, 2.113] | Holm p = 0.500732 | 690.54 | 39.58 |
| scGPT-human-ridge | 18 | 1.606 [1.174, 2.274] | Holm p = 1 | 691.59 | 42.08 |
| scGPT-pancancer-ridge | 19 | 1.615 [1.189, 2.280] | Holm p = 1 | 691.89 | 42.50 |
| Geneformer-v2-ridge | 20 | 1.622 [1.201, 2.264] | Holm p = 1 | 693.59 | 40.23 |
| scPRINT-ridge | 21 | 1.639 [1.203, 2.391] | Holm p = 0.705566 | 691.91 | 33.52 |
| GenePert | 22 | 1.683 [1.121, 2.521] | Holm p = 1 | 2334.18 | 165.45 |
| GenePT-ridge | 23 | 1.728 [1.263, 2.476] | Holm p = 0.397461 | 714.34 | 39.86 |
| GEARS-fitness | 24 | 1.760 [1.158, 2.801] | Holm p = 1 | 1211.15 | 255.48 |
| DeKegel-RF | 25 | 1.894 [1.129, 3.187] | Holm p = 1 | 705.08 | 236.80 |

#### Development, k = 5, CRISPRi

3 labs, 3 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MIN | k-shot | 1 | 0.666 [0.379, 0.949] |  | 558.55 | 26.67 |
| MID | k-shot | 2 | 0.687 [0.364, 1.135] | Holm p = 1 | 558.13 | 27.03 |
| FS_LIN5_lam | k-shot | 3 | 0.721 [0.393, 1.282] | Holm p = 1 | 558.29 | 26.88 |
| Opal-v1-API-K562 | k-shot | 4 | 0.737 [0.364, 1.159] | Holm p = 1 | 1071.80 | 33.64 |
| Singles-ridge | k-shot | 5 | 0.834 [0.406, 1.918] | Holm p = 1 | 559.36 | 25.59 |
| ADD | k-shot | 6 | 0.849 [0.411, 1.935] | Holm p = 1 | 557.59 | 26.77 |
| NG-MC | k-shot | 7 | 0.928 [0.450, 2.177] | Holm p = 1 | 641.63 | 169.44 |
| UCE-33L-ridge | k-shot | 8 | 0.938 [0.548, 2.069] | Holm p = 1 | 690.81 | 41.06 |
| AE-Linear | k-shot | 9 | 0.969 [0.496, 2.242] | Holm p = 1 | 791.33 | 67.88 |
| GeneCompass-ridge | k-shot | 10 | 0.970 [0.538, 2.342] | Holm p = 1 | 692.88 | 40.02 |
| scFoundation-ridge | k-shot | 11 | 0.995 [0.623, 2.157] | Holm p = 1 | 692.50 | 34.69 |
| NetProp | k-shot | 12 | 1.000 [0.999, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| scGPT-human-ridge | k-shot | 12 | 1.000 [0.610, 2.207] | Holm p = 1 | 691.59 | 42.08 |
| Geneformer-104M-ridge | k-shot | 14 | 1.002 [0.525, 2.364] | Holm p = 1 | 686.70 | 44.47 |
| Geneformer-v2-ridge | k-shot | 15 | 1.018 [0.598, 2.357] | Holm p = 1 | 693.59 | 40.23 |
| scBIG-module-ridge | k-shot | 16 | 1.030 [0.571, 2.366] | Holm p = 1 | 632.45 | 25.75 |
| SCimilarity-ridge | k-shot | 17 | 1.058 [0.641, 2.365] | Holm p = 1 | 750.58 | 34.58 |
| scGPT-PCA-ridge | k-shot | 18 | 1.111 [0.709, 2.334] | Holm p = 1 | 666.01 | 42.83 |
| scGPT-pancancer-ridge | k-shot | 19 | 1.123 [0.732, 2.589] | Holm p = 1 | 691.89 | 42.50 |
| scPRINT-ridge | k-shot | 20 | 1.185 [0.744, 2.559] | Holm p = 1 | 691.91 | 33.52 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 1.219 [0.754, 2.912] | Holm p = 1 | 803.91 | 37.48 |
| ESM2-ridge | k-shot | 22 | 1.225 [0.790, 2.797] | Holm p = 1 | 690.54 | 39.58 |
| GenePT-ridge | k-shot | 23 | 1.296 [0.783, 2.883] | Holm p = 1 | 714.34 | 39.86 |
| GenePert | k-shot | 24 | 1.421 [0.868, 3.504] | Holm p = 1 | 2334.18 | 165.45 |
| GEARS-fitness | k-shot | 25 | 1.922 [1.125, 4.397] | Holm p = 1 | 1211.15 | 255.48 |
| DeKegel-RF | k-shot | 26 | 1.923 [0.795, 7.160] | Holm p = 1 | 705.08 | 236.80 |

#### Development, k = 5, Knockout

14 labs, 14 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.815 [0.450, 1.231] |  | 557.59 | 26.77 |
| MID | k-shot | 2 | 0.839 [0.499, 1.218] | Holm p = 1 | 558.13 | 27.03 |
| Opal-v1-API-K562 | k-shot | 3 | 0.852 [0.507, 1.234] | Holm p = 1 | 1071.80 | 33.64 |
| Singles-ridge | k-shot | 4 | 0.887 [0.560, 1.247] | Holm p = 1 | 559.36 | 25.59 |
| UCE-33L-ridge | k-shot | 5 | 0.928 [0.582, 1.310] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 6 | 0.931 [0.589, 1.309] | Holm p = 1 | 692.50 | 34.69 |
| scBIG-module-ridge | k-shot | 7 | 0.960 [0.625, 1.334] | Holm p = 0.0754395 | 632.45 | 25.75 |
| MIN | k-shot | 8 | 0.970 [0.630, 1.358] | Holm p = 1 | 558.55 | 26.67 |
| GeneCompass-ridge | k-shot | 9 | 0.979 [0.649, 1.347] | Holm p = 1 | 692.88 | 40.02 |
| Geneformer-v2-ridge | k-shot | 10 | 0.984 [0.631, 1.384] | Holm p = 1 | 693.59 | 40.23 |
| NetProp | k-shot | 11 | 0.999 [0.997, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| scGPT-pancancer-ridge | k-shot | 12 | 1.012 [0.661, 1.413] | Holm p = 0.141113 | 691.89 | 42.50 |
| NG-MC | k-shot | 13 | 1.020 [0.663, 1.473] | Holm p = 0.341064 | 641.63 | 169.44 |
| scGPT-human-ridge | k-shot | 14 | 1.029 [0.677, 1.428] | Holm p = 0.141113 | 691.59 | 42.08 |
| Geneformer-104M-ridge | k-shot | 15 | 1.032 [0.660, 1.452] | Holm p = 0.0754395 | 686.70 | 44.47 |
| FS_LIN5_lam | k-shot | 16 | 1.041 [0.665, 1.469] | Holm p = 1 | 558.29 | 26.88 |
| SCimilarity-ridge | k-shot | 17 | 1.091 [0.704, 1.533] | Holm p = 0.0396729 | 750.58 | 34.58 |
| scPRINT-ridge | k-shot | 18 | 1.095 [0.736, 1.526] | Holm p = 0.0396729 | 691.91 | 33.52 |
| ESM2-ridge | k-shot | 19 | 1.102 [0.734, 1.529] | Holm p = 0.141113 | 690.54 | 39.58 |
| CellGemma-A-token (embedding baseline) | k-shot | 20 | 1.130 [0.790, 1.556] | Holm p = 1 | 803.91 | 37.48 |
| scGPT-PCA-ridge | k-shot | 21 | 1.131 [0.796, 1.519] | Holm p = 0.169067 | 666.01 | 42.83 |
| AE-Linear | k-shot | 22 | 1.150 [0.825, 1.528] | Holm p = 0.108398 | 791.33 | 67.88 |
| GenePT-ridge | k-shot | 23 | 1.204 [0.837, 1.641] | Holm p = 0.0396729 | 714.34 | 39.86 |
| GenePert | k-shot | 24 | 1.555 [1.138, 2.110] | Holm p = 0.0754395 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 1.572 [1.057, 2.306] | Holm p = 0.256836 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.754 [1.222, 2.588] | Holm p = 0.714111 | 1211.15 | 255.48 |

#### Development, k = 10, CRISPRi

3 labs, 3 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| FS_LIN5_lam | k-shot | 1 | 0.559 [0.364, 0.836] |  | 558.29 | 26.88 |
| MIN | k-shot | 2 | 0.576 [0.370, 0.893] | Holm p = 1 | 558.55 | 26.67 |
| MID | k-shot | 3 | 0.584 [0.353, 0.982] | Holm p = 1 | 558.13 | 27.03 |
| Opal-v1-API-K562 | k-shot | 4 | 0.612 [0.353, 1.039] | Holm p = 1 | 1071.80 | 33.64 |
| Singles-ridge | k-shot | 5 | 0.622 [0.354, 1.188] | Holm p = 1 | 559.36 | 25.59 |
| ADD | k-shot | 6 | 0.627 [0.349, 1.226] | Holm p = 1 | 557.59 | 26.77 |
| NG-MC | k-shot | 7 | 0.689 [0.413, 1.354] | Holm p = 1 | 641.63 | 169.44 |
| AE-Linear | k-shot | 8 | 0.733 [0.444, 1.424] | Holm p = 1 | 791.33 | 67.88 |
| UCE-33L-ridge | k-shot | 9 | 0.753 [0.505, 1.475] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 10 | 0.775 [0.536, 1.519] | Holm p = 1 | 692.50 | 34.69 |
| Geneformer-104M-ridge | k-shot | 11 | 0.778 [0.468, 1.677] | Holm p = 1 | 686.70 | 44.47 |
| GeneCompass-ridge | k-shot | 12 | 0.788 [0.517, 1.635] | Holm p = 1 | 692.88 | 40.02 |
| Geneformer-v2-ridge | k-shot | 13 | 0.801 [0.534, 1.654] | Holm p = 1 | 693.59 | 40.23 |
| scBIG-module-ridge | k-shot | 14 | 0.806 [0.548, 1.633] | Holm p = 1 | 632.45 | 25.75 |
| SCimilarity-ridge | k-shot | 15 | 0.807 [0.565, 1.568] | Holm p = 1 | 750.58 | 34.58 |
| scGPT-human-ridge | k-shot | 16 | 0.823 [0.572, 1.689] | Holm p = 1 | 691.59 | 42.08 |
| scGPT-PCA-ridge | k-shot | 17 | 0.917 [0.630, 1.824] | Holm p = 1 | 666.01 | 42.83 |
| scGPT-pancancer-ridge | k-shot | 18 | 0.930 [0.577, 2.057] | Holm p = 1 | 691.89 | 42.50 |
| CellGemma-A-token (embedding baseline) | k-shot | 19 | 0.945 [0.638, 1.986] | Holm p = 1 | 803.91 | 37.48 |
| scPRINT-ridge | k-shot | 20 | 0.947 [0.586, 1.943] | Holm p = 1 | 691.91 | 33.52 |
| NetProp | k-shot | 21 | 0.999 [0.998, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| GenePT-ridge | k-shot | 22 | 1.042 [0.586, 2.348] | Holm p = 1 | 714.34 | 39.86 |
| ESM2-ridge | k-shot | 23 | 1.046 [0.600, 2.327] | Holm p = 1 | 690.54 | 39.58 |
| GenePert | k-shot | 24 | 1.108 [0.658, 2.479] | Holm p = 1 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 1.678 [0.747, 6.436] | Holm p = 1 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.801 [0.941, 4.446] | Holm p = 1 | 1211.15 | 255.48 |

#### Development, k = 10, Knockout

14 labs, 14 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.677 [0.379, 0.984] |  | 557.59 | 26.77 |
| MID | k-shot | 2 | 0.695 [0.404, 0.994] | Holm p = 1 | 558.13 | 27.03 |
| Singles-ridge | k-shot | 2 | 0.695 [0.403, 0.989] | Holm p = 1 | 559.36 | 25.59 |
| Opal-v1-API-K562 | k-shot | 4 | 0.712 [0.414, 1.016] | Holm p = 1 | 1071.80 | 33.64 |
| UCE-33L-ridge | k-shot | 5 | 0.719 [0.427, 1.007] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 6 | 0.730 [0.436, 1.019] | Holm p = 1 | 692.50 | 34.69 |
| MIN | k-shot | 7 | 0.748 [0.464, 1.040] | Holm p = 1 | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 8 | 0.765 [0.476, 1.055] | Holm p = 1 | 558.29 | 26.88 |
| scBIG-module-ridge | k-shot | 9 | 0.769 [0.480, 1.057] | Holm p = 0.85083 | 632.45 | 25.75 |
| Geneformer-v2-ridge | k-shot | 10 | 0.779 [0.481, 1.080] | Holm p = 1 | 693.59 | 40.23 |
| GeneCompass-ridge | k-shot | 11 | 0.781 [0.494, 1.069] | Holm p = 1 | 692.88 | 40.02 |
| scGPT-pancancer-ridge | k-shot | 12 | 0.820 [0.526, 1.118] | Holm p = 0.0396729 | 691.89 | 42.50 |
| scGPT-human-ridge | k-shot | 13 | 0.825 [0.538, 1.128] | Holm p = 0.542725 | 691.59 | 42.08 |
| Geneformer-104M-ridge | k-shot | 14 | 0.865 [0.571, 1.183] | Holm p = 0.105103 | 686.70 | 44.47 |
| NG-MC | k-shot | 15 | 0.874 [0.600, 1.201] | Holm p = 0.105103 | 641.63 | 169.44 |
| scPRINT-ridge | k-shot | 16 | 0.881 [0.575, 1.221] | Holm p = 0.0773926 | 691.91 | 33.52 |
| ESM2-ridge | k-shot | 17 | 0.897 [0.584, 1.235] | Holm p = 0.0773926 | 690.54 | 39.58 |
| SCimilarity-ridge | k-shot | 18 | 0.911 [0.593, 1.254] | Holm p = 0.196289 | 750.58 | 34.58 |
| AE-Linear | k-shot | 19 | 0.950 [0.672, 1.250] | Holm p = 0.0396729 | 791.33 | 67.88 |
| CellGemma-A-token (embedding baseline) | k-shot | 20 | 0.961 [0.696, 1.278] | Holm p = 1 | 803.91 | 37.48 |
| GenePT-ridge | k-shot | 21 | 0.964 [0.644, 1.320] | Holm p = 0.225586 | 714.34 | 39.86 |
| scGPT-PCA-ridge | k-shot | 22 | 0.965 [0.697, 1.255] | Holm p = 0.0773926 | 666.01 | 42.83 |
| NetProp | k-shot | 23 | 0.997 [0.993, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| GenePert | k-shot | 24 | 1.290 [0.952, 1.757] | Holm p = 0.0773926 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 1.357 [0.945, 1.964] | Holm p = 0.395142 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.440 [1.020, 2.124] | Holm p = 0.824219 | 1211.15 | 255.48 |

#### Development, k = 20, CRISPRi

3 labs, 3 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MIN | k-shot | 1 | 0.508 [0.316, 0.758] |  | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 1 | 0.508 [0.322, 0.756] | Holm p = 1 | 558.29 | 26.88 |
| MID | k-shot | 3 | 0.509 [0.307, 0.785] | Holm p = 1 | 558.13 | 27.03 |
| ADD | k-shot | 4 | 0.526 [0.302, 0.881] | Holm p = 1 | 557.59 | 26.77 |
| Singles-ridge | k-shot | 5 | 0.527 [0.308, 0.876] | Holm p = 1 | 559.36 | 25.59 |
| Opal-v1-API-K562 | k-shot | 6 | 0.543 [0.307, 0.829] | Holm p = 1 | 1071.80 | 33.64 |
| NG-MC | k-shot | 7 | 0.570 [0.341, 0.995] | Holm p = 1 | 641.63 | 169.44 |
| AE-Linear | k-shot | 8 | 0.617 [0.398, 1.040] | Holm p = 1 | 791.33 | 67.88 |
| Geneformer-104M-ridge | k-shot | 9 | 0.619 [0.395, 1.080] | Holm p = 1 | 686.70 | 44.47 |
| UCE-33L-ridge | k-shot | 10 | 0.639 [0.436, 1.101] | Holm p = 1 | 690.81 | 41.06 |
| GeneCompass-ridge | k-shot | 11 | 0.681 [0.453, 1.277] | Holm p = 1 | 692.88 | 40.02 |
| SCimilarity-ridge | k-shot | 12 | 0.687 [0.484, 1.195] | Holm p = 1 | 750.58 | 34.58 |
| scFoundation-ridge | k-shot | 12 | 0.687 [0.490, 1.223] | Holm p = 1 | 692.50 | 34.69 |
| scBIG-module-ridge | k-shot | 14 | 0.701 [0.502, 1.196] | Holm p = 1 | 632.45 | 25.75 |
| Geneformer-v2-ridge | k-shot | 15 | 0.704 [0.517, 1.236] | Holm p = 1 | 693.59 | 40.23 |
| scGPT-human-ridge | k-shot | 16 | 0.710 [0.490, 1.323] | Holm p = 1 | 691.59 | 42.08 |
| scGPT-PCA-ridge | k-shot | 17 | 0.739 [0.572, 1.210] | Holm p = 1 | 666.01 | 42.83 |
| scGPT-pancancer-ridge | k-shot | 18 | 0.782 [0.545, 1.491] | Holm p = 1 | 691.89 | 42.50 |
| CellGemma-A-token (embedding baseline) | k-shot | 19 | 0.796 [0.576, 1.491] | Holm p = 1 | 803.91 | 37.48 |
| scPRINT-ridge | k-shot | 20 | 0.836 [0.555, 1.654] | Holm p = 1 | 691.91 | 33.52 |
| GenePT-ridge | k-shot | 21 | 0.907 [0.556, 1.795] | Holm p = 1 | 714.34 | 39.86 |
| ESM2-ridge | k-shot | 22 | 0.923 [0.566, 1.845] | Holm p = 1 | 690.54 | 39.58 |
| GenePert | k-shot | 23 | 0.958 [0.594, 1.944] | Holm p = 1 | 2334.18 | 165.45 |
| NetProp | k-shot | 24 | 0.998 [0.996, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| DeKegel-RF | k-shot | 25 | 1.430 [0.624, 5.029] | Holm p = 1 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.602 [0.932, 3.551] | Holm p = 1 | 1211.15 | 255.48 |

#### Development, k = 20, Knockout

14 labs, 14 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MID | k-shot | 1 | 0.537 [0.302, 0.787] |  | 558.13 | 27.03 |
| ADD | k-shot | 2 | 0.538 [0.299, 0.789] | Holm p = 1 | 557.59 | 26.77 |
| Singles-ridge | k-shot | 3 | 0.544 [0.306, 0.798] | Holm p = 1 | 559.36 | 25.59 |
| MIN | k-shot | 4 | 0.545 [0.311, 0.791] | Holm p = 1 | 558.55 | 26.67 |
| Opal-v1-API-K562 | k-shot | 5 | 0.551 [0.309, 0.805] | Holm p = 0.582031 | 1071.80 | 33.64 |
| FS_LIN5_lam | k-shot | 6 | 0.554 [0.318, 0.799] | Holm p = 1 | 558.29 | 26.88 |
| UCE-33L-ridge | k-shot | 7 | 0.562 [0.326, 0.814] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 8 | 0.572 [0.332, 0.827] | Holm p = 1 | 692.50 | 34.69 |
| Geneformer-v2-ridge | k-shot | 9 | 0.604 [0.359, 0.867] | Holm p = 1 | 693.59 | 40.23 |
| scBIG-module-ridge | k-shot | 10 | 0.606 [0.374, 0.853] | Holm p = 0.236816 | 632.45 | 25.75 |
| GeneCompass-ridge | k-shot | 11 | 0.615 [0.382, 0.862] | Holm p = 0.0396729 | 692.88 | 40.02 |
| scGPT-pancancer-ridge | k-shot | 12 | 0.641 [0.404, 0.914] | Holm p = 0.0705566 | 691.89 | 42.50 |
| scGPT-human-ridge | k-shot | 13 | 0.652 [0.420, 0.916] | Holm p = 0.173462 | 691.59 | 42.08 |
| Geneformer-104M-ridge | k-shot | 14 | 0.689 [0.450, 0.965] | Holm p = 0.0919189 | 686.70 | 44.47 |
| scPRINT-ridge | k-shot | 15 | 0.701 [0.450, 1.005] | Holm p = 0.0705566 | 691.91 | 33.52 |
| NG-MC | k-shot | 16 | 0.714 [0.481, 1.009] | Holm p = 0.0705566 | 641.63 | 169.44 |
| ESM2-ridge | k-shot | 16 | 0.714 [0.459, 1.013] | Holm p = 0.0396729 | 690.54 | 39.58 |
| SCimilarity-ridge | k-shot | 18 | 0.720 [0.463, 1.030] | Holm p = 0.0705566 | 750.58 | 34.58 |
| AE-Linear | k-shot | 19 | 0.754 [0.536, 1.010] | Holm p = 0.0396729 | 791.33 | 67.88 |
| scGPT-PCA-ridge | k-shot | 20 | 0.765 [0.545, 1.042] | Holm p = 0.0705566 | 666.01 | 42.83 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.766 [0.547, 1.061] | Holm p = 0.479126 | 803.91 | 37.48 |
| GenePT-ridge | k-shot | 22 | 0.768 [0.514, 1.088] | Holm p = 0.156006 | 714.34 | 39.86 |
| NetProp | k-shot | 23 | 0.994 [0.986, 0.999] | Holm p = 0.116211 | 567.59 | 73.19 |
| GenePert | k-shot | 24 | 1.022 [0.722, 1.446] | Holm p = 0.0396729 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 1.086 [0.726, 1.601] | Holm p = 0.116211 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.182 [0.790, 1.812] | Holm p = 0.291992 | 1211.15 | 255.48 |

#### Development, k = 50, CRISPRi

3 labs, 3 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.438 [0.282, 0.617] |  | 557.59 | 26.77 |
| Singles-ridge | k-shot | 2 | 0.439 [0.284, 0.618] | Holm p = 1 | 559.36 | 25.59 |
| MID | k-shot | 3 | 0.443 [0.285, 0.630] | Holm p = 1 | 558.13 | 27.03 |
| MIN | k-shot | 4 | 0.449 [0.289, 0.647] | Holm p = 1 | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 5 | 0.450 [0.292, 0.647] | Holm p = 1 | 558.29 | 26.88 |
| Opal-v1-API-K562 | k-shot | 6 | 0.474 [0.285, 0.703] | Holm p = 1 | 1071.80 | 33.64 |
| NG-MC | k-shot | 7 | 0.492 [0.323, 0.757] | Holm p = 1 | 641.63 | 169.44 |
| AE-Linear | k-shot | 8 | 0.518 [0.369, 0.749] | Holm p = 1 | 791.33 | 67.88 |
| Geneformer-104M-ridge | k-shot | 9 | 0.544 [0.379, 0.852] | Holm p = 1 | 686.70 | 44.47 |
| UCE-33L-ridge | k-shot | 10 | 0.546 [0.403, 0.832] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 11 | 0.576 [0.439, 0.894] | Holm p = 1 | 692.50 | 34.69 |
| GeneCompass-ridge | k-shot | 12 | 0.579 [0.428, 0.934] | Holm p = 1 | 692.88 | 40.02 |
| SCimilarity-ridge | k-shot | 13 | 0.583 [0.450, 0.898] | Holm p = 1 | 750.58 | 34.58 |
| scBIG-module-ridge | k-shot | 14 | 0.601 [0.448, 0.978] | Holm p = 1 | 632.45 | 25.75 |
| Geneformer-v2-ridge | k-shot | 15 | 0.602 [0.463, 0.966] | Holm p = 1 | 693.59 | 40.23 |
| scGPT-human-ridge | k-shot | 16 | 0.610 [0.452, 1.029] | Holm p = 1 | 691.59 | 42.08 |
| scGPT-PCA-ridge | k-shot | 17 | 0.647 [0.504, 0.970] | Holm p = 1 | 666.01 | 42.83 |
| scGPT-pancancer-ridge | k-shot | 18 | 0.691 [0.488, 1.203] | Holm p = 1 | 691.89 | 42.50 |
| CellGemma-A-token (embedding baseline) | k-shot | 19 | 0.704 [0.521, 1.260] | Holm p = 1 | 803.91 | 37.48 |
| scPRINT-ridge | k-shot | 20 | 0.712 [0.491, 1.241] | Holm p = 1 | 691.91 | 33.52 |
| GenePT-ridge | k-shot | 21 | 0.780 [0.501, 1.441] | Holm p = 1 | 714.34 | 39.86 |
| ESM2-ridge | k-shot | 22 | 0.781 [0.506, 1.359] | Holm p = 1 | 690.54 | 39.58 |
| GenePert | k-shot | 23 | 0.858 [0.530, 1.635] | Holm p = 1 | 2334.18 | 165.45 |
| NetProp | k-shot | 24 | 0.997 [0.990, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| DeKegel-RF | k-shot | 25 | 1.283 [0.595, 4.475] | Holm p = 1 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.423 [0.799, 3.228] | Holm p = 1 | 1211.15 | 255.48 |

#### Development, k = 50, Knockout

14 labs, 14 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.460 [0.256, 0.688] |  | 557.59 | 26.77 |
| Singles-ridge | k-shot | 2 | 0.461 [0.257, 0.688] | Holm p = 1 | 559.36 | 25.59 |
| MID | k-shot | 2 | 0.461 [0.257, 0.688] | Holm p = 1 | 558.13 | 27.03 |
| MIN | k-shot | 4 | 0.464 [0.260, 0.690] | Holm p = 1 | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 5 | 0.465 [0.263, 0.691] | Holm p = 1 | 558.29 | 26.88 |
| UCE-33L-ridge | k-shot | 6 | 0.474 [0.274, 0.698] | Holm p = 1 | 690.81 | 41.06 |
| Opal-v1-API-K562 | k-shot | 7 | 0.476 [0.265, 0.713] | Holm p = 0.531006 | 1071.80 | 33.64 |
| scFoundation-ridge | k-shot | 8 | 0.487 [0.283, 0.715] | Holm p = 0.191406 | 692.50 | 34.69 |
| Geneformer-v2-ridge | k-shot | 9 | 0.517 [0.310, 0.756] | Holm p = 0.930542 | 693.59 | 40.23 |
| scBIG-module-ridge | k-shot | 10 | 0.520 [0.324, 0.743] | Holm p = 0.137939 | 632.45 | 25.75 |
| GeneCompass-ridge | k-shot | 11 | 0.524 [0.331, 0.749] | Holm p = 0.295654 | 692.88 | 40.02 |
| scGPT-pancancer-ridge | k-shot | 12 | 0.549 [0.349, 0.786] | Holm p = 0.117676 | 691.89 | 42.50 |
| scGPT-human-ridge | k-shot | 13 | 0.554 [0.353, 0.794] | Holm p = 0.541138 | 691.59 | 42.08 |
| Geneformer-104M-ridge | k-shot | 14 | 0.598 [0.388, 0.853] | Holm p = 0.117676 | 686.70 | 44.47 |
| ESM2-ridge | k-shot | 15 | 0.603 [0.388, 0.863] | Holm p = 0.0396729 | 690.54 | 39.58 |
| scPRINT-ridge | k-shot | 16 | 0.605 [0.389, 0.872] | Holm p = 0.0396729 | 691.91 | 33.52 |
| NG-MC | k-shot | 17 | 0.619 [0.414, 0.894] | Holm p = 0.0396729 | 641.63 | 169.44 |
| SCimilarity-ridge | k-shot | 18 | 0.620 [0.400, 0.900] | Holm p = 0.0673828 | 750.58 | 34.58 |
| GenePT-ridge | k-shot | 19 | 0.651 [0.430, 0.937] | Holm p = 0.137939 | 714.34 | 39.86 |
| AE-Linear | k-shot | 20 | 0.652 [0.458, 0.892] | Holm p = 0.0396729 | 791.33 | 67.88 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.656 [0.460, 0.922] | Holm p = 0.322266 | 803.91 | 37.48 |
| scGPT-PCA-ridge | k-shot | 22 | 0.657 [0.465, 0.904] | Holm p = 0.0673828 | 666.01 | 42.83 |
| GenePert | k-shot | 23 | 0.896 [0.615, 1.291] | Holm p = 0.0396729 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 24 | 0.952 [0.624, 1.425] | Holm p = 0.137939 | 705.08 | 236.80 |
| NetProp | k-shot | 25 | 0.986 [0.968, 0.998] | Holm p = 0.0396729 | 567.59 | 73.19 |
| GEARS-fitness | k-shot | 26 | 1.031 [0.687, 1.593] | Holm p = 0.231934 | 1211.15 | 255.48 |

#### Retrospective SHEN26, k = 0, Knockout

1 labs, 2 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MID | 1 | 1.000 [1.000, 1.000] |  | 260.62 | 1.33 |
| NetProp | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 271.36 | 10.72 |
| Opal-v1-API-K562 | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 719.59 | 2.55 |
| scPRINT-ridge | 4 | 1.017 [0.990, 1.045] | Holm p = 1 | 414.61 | 2.23 |
| scGPT-pancancer-ridge | 5 | 1.029 [0.997, 1.062] | Holm p = 1 | 413.54 | 2.47 |
| ESM2-ridge | 6 | 1.033 [0.995, 1.072] | Holm p = 1 | 410.77 | 1.91 |
| Geneformer-v2-ridge | 7 | 1.035 [0.998, 1.074] | Holm p = 1 | 415.00 | 2.58 |
| CellGemma-A-token (embedding baseline) | 8 | 1.040 [1.028, 1.052] | Holm p = 1 | 560.18 | 3.34 |
| GeneCompass-ridge | 9 | 1.043 [1.013, 1.074] | Holm p = 1 | 413.49 | 2.48 |
| scGPT-human-ridge | 10 | 1.051 [1.029, 1.074] | Holm p = 1 | 414.30 | 2.41 |
| UCE-33L-ridge | 11 | 1.052 [1.012, 1.093] | Holm p = 1 | 415.40 | 2.58 |
| Singles-ridge | 11 | 1.052 [1.043, 1.062] | Holm p = 1 | 295.15 | 1.42 |
| scFoundation-ridge | 13 | 1.059 [1.024, 1.096] | Holm p = 1 | 415.68 | 2.34 |
| scBIG-module-ridge | 14 | 1.069 [1.051, 1.088] | Holm p = 1 | 369.09 | 2.70 |
| ADD | 15 | 1.104 [1.041, 1.169] | Holm p = 1 | 258.21 | 1.38 |
| NG-MC | 16 | 1.124 [1.059, 1.193] | Holm p = 1 | 412.61 | 6.92 |
| GEARS-fitness | 17 | 1.130 [1.116, 1.144] | Holm p = 1 | 835.38 | 18.81 |
| GenePT-ridge | 18 | 1.138 [1.123, 1.154] | Holm p = 1 | 425.59 | 1.92 |
| Geneformer-104M-ridge | 19 | 1.158 [1.065, 1.260] | Holm p = 1 | 436.43 | 2.72 |
| SCimilarity-ridge | 20 | 1.193 [1.118, 1.274] | Holm p = 1 | 505.31 | 2.41 |
| AE-Linear | 21 | 1.214 [1.125, 1.310] | Holm p = 1 | 542.74 | 3.41 |
| scGPT-PCA-ridge | 22 | 1.216 [1.110, 1.333] | Holm p = 1 | 398.89 | 2.55 |
| MIN | 23 | 1.296 [1.250, 1.344] | Holm p = 1 | 258.65 | 1.39 |
| DeKegel-RF | 24 | 1.410 [1.283, 1.549] | Holm p = 1 | 402.19 | 8.39 |
| GenePert | 25 | 1.579 [1.426, 1.748] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 5, Knockout

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 271.36 | 10.72 |
| MID | k-shot | 2 | 1.219 [1.125, 1.321] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 2 | 1.219 [1.125, 1.321] | Holm p = 1 | 719.59 | 2.55 |
| MIN | k-shot | 4 | 1.236 [1.136, 1.344] | Holm p = 1 | 258.65 | 1.39 |
| ADD | k-shot | 5 | 1.244 [1.149, 1.347] | Holm p = 1 | 258.21 | 1.38 |
| Singles-ridge | k-shot | 6 | 1.251 [1.138, 1.375] | Holm p = 1 | 295.15 | 1.42 |
| scBIG-module-ridge | k-shot | 7 | 1.256 [1.164, 1.356] | Holm p = 1 | 369.09 | 2.70 |
| UCE-33L-ridge | k-shot | 8 | 1.267 [1.141, 1.407] | Holm p = 1 | 415.40 | 2.58 |
| Geneformer-v2-ridge | k-shot | 8 | 1.267 [1.145, 1.403] | Holm p = 1 | 415.00 | 2.58 |
| NG-MC | k-shot | 10 | 1.270 [1.173, 1.375] | Holm p = 1 | 412.61 | 6.92 |
| scFoundation-ridge | k-shot | 11 | 1.271 [1.156, 1.397] | Holm p = 1 | 415.68 | 2.34 |
| FS_LIN5_lam | k-shot | 12 | 1.281 [1.137, 1.444] | Holm p = 1 | 258.07 | 1.31 |
| Geneformer-104M-ridge | k-shot | 13 | 1.284 [1.198, 1.376] | Holm p = 1 | 436.43 | 2.72 |
| GeneCompass-ridge | k-shot | 14 | 1.285 [1.180, 1.399] | Holm p = 1 | 413.49 | 2.48 |
| scGPT-pancancer-ridge | k-shot | 15 | 1.292 [1.172, 1.423] | Holm p = 1 | 413.54 | 2.47 |
| CellGemma-A-token (embedding baseline) | k-shot | 16 | 1.296 [1.236, 1.358] | Holm p = 1 | 560.18 | 3.34 |
| scGPT-human-ridge | k-shot | 17 | 1.309 [1.197, 1.431] | Holm p = 1 | 414.30 | 2.41 |
| DeKegel-RF | k-shot | 18 | 1.321 [1.252, 1.393] | Holm p = 1 | 402.19 | 8.39 |
| scGPT-PCA-ridge | k-shot | 19 | 1.328 [1.260, 1.400] | Holm p = 1 | 398.89 | 2.55 |
| scPRINT-ridge | k-shot | 20 | 1.329 [1.205, 1.466] | Holm p = 1 | 414.61 | 2.23 |
| SCimilarity-ridge | k-shot | 21 | 1.330 [1.243, 1.423] | Holm p = 1 | 505.31 | 2.41 |
| ESM2-ridge | k-shot | 22 | 1.374 [1.241, 1.521] | Holm p = 1 | 410.77 | 1.91 |
| AE-Linear | k-shot | 23 | 1.385 [1.292, 1.485] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 24 | 1.484 [1.365, 1.614] | Holm p = 1 | 425.59 | 1.92 |
| GEARS-fitness | k-shot | 25 | 1.588 [1.533, 1.646] | Holm p = 1 | 835.38 | 18.81 |
| GenePert | k-shot | 26 | 1.688 [1.564, 1.822] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 10, Knockout

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 271.36 | 10.72 |
| MID | k-shot | 2 | 1.167 [1.110, 1.226] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 2 | 1.167 [1.110, 1.226] | Holm p = 1 | 719.59 | 2.55 |
| MIN | k-shot | 2 | 1.167 [1.107, 1.230] | Holm p = 1 | 258.65 | 1.39 |
| ADD | k-shot | 5 | 1.177 [1.122, 1.235] | Holm p = 1 | 258.21 | 1.38 |
| FS_LIN5_lam | k-shot | 6 | 1.190 [1.127, 1.257] | Holm p = 1 | 258.07 | 1.31 |
| Singles-ridge | k-shot | 7 | 1.191 [1.132, 1.252] | Holm p = 1 | 295.15 | 1.42 |
| UCE-33L-ridge | k-shot | 8 | 1.198 [1.134, 1.265] | Holm p = 1 | 415.40 | 2.58 |
| Geneformer-v2-ridge | k-shot | 8 | 1.198 [1.138, 1.261] | Holm p = 1 | 415.00 | 2.58 |
| NG-MC | k-shot | 10 | 1.203 [1.150, 1.259] | Holm p = 1 | 412.61 | 6.92 |
| CellGemma-A-token (embedding baseline) | k-shot | 11 | 1.205 [1.189, 1.221] | Holm p = 1 | 560.18 | 3.34 |
| Geneformer-104M-ridge | k-shot | 12 | 1.207 [1.168, 1.246] | Holm p = 1 | 436.43 | 2.72 |
| scBIG-module-ridge | k-shot | 12 | 1.207 [1.155, 1.262] | Holm p = 1 | 369.09 | 2.70 |
| GeneCompass-ridge | k-shot | 14 | 1.212 [1.161, 1.265] | Holm p = 1 | 413.49 | 2.48 |
| scFoundation-ridge | k-shot | 14 | 1.212 [1.148, 1.278] | Holm p = 1 | 415.68 | 2.34 |
| scGPT-pancancer-ridge | k-shot | 16 | 1.217 [1.162, 1.276] | Holm p = 1 | 413.54 | 2.47 |
| scGPT-human-ridge | k-shot | 17 | 1.234 [1.190, 1.278] | Holm p = 1 | 414.30 | 2.41 |
| scGPT-PCA-ridge | k-shot | 18 | 1.239 [1.186, 1.293] | Holm p = 1 | 398.89 | 2.55 |
| DeKegel-RF | k-shot | 19 | 1.241 [1.197, 1.288] | Holm p = 1 | 402.19 | 8.39 |
| SCimilarity-ridge | k-shot | 20 | 1.242 [1.196, 1.290] | Holm p = 1 | 505.31 | 2.41 |
| scPRINT-ridge | k-shot | 21 | 1.247 [1.197, 1.299] | Holm p = 1 | 414.61 | 2.23 |
| ESM2-ridge | k-shot | 22 | 1.280 [1.209, 1.356] | Holm p = 1 | 410.77 | 1.91 |
| AE-Linear | k-shot | 23 | 1.327 [1.280, 1.377] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 24 | 1.426 [1.357, 1.498] | Holm p = 1 | 425.59 | 1.92 |
| GEARS-fitness | k-shot | 25 | 1.471 [1.451, 1.491] | Holm p = 1 | 835.38 | 18.81 |
| GenePert | k-shot | 26 | 1.522 [1.465, 1.581] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 20, Knockout

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 271.36 | 10.72 |
| MIN | k-shot | 2 | 1.101 [1.042, 1.164] | Holm p = 1 | 258.65 | 1.39 |
| MID | k-shot | 3 | 1.102 [1.043, 1.165] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 3 | 1.102 [1.043, 1.165] | Holm p = 1 | 719.59 | 2.55 |
| ADD | k-shot | 5 | 1.106 [1.047, 1.168] | Holm p = 1 | 258.21 | 1.38 |
| FS_LIN5_lam | k-shot | 6 | 1.109 [1.039, 1.184] | Holm p = 1 | 258.07 | 1.31 |
| Singles-ridge | k-shot | 7 | 1.110 [1.045, 1.179] | Holm p = 1 | 295.15 | 1.42 |
| UCE-33L-ridge | k-shot | 8 | 1.117 [1.052, 1.186] | Holm p = 1 | 415.40 | 2.58 |
| Geneformer-v2-ridge | k-shot | 9 | 1.118 [1.054, 1.186] | Holm p = 1 | 415.00 | 2.58 |
| GeneCompass-ridge | k-shot | 10 | 1.126 [1.062, 1.193] | Holm p = 1 | 413.49 | 2.48 |
| scFoundation-ridge | k-shot | 11 | 1.127 [1.062, 1.196] | Holm p = 1 | 415.68 | 2.34 |
| scBIG-module-ridge | k-shot | 12 | 1.130 [1.074, 1.189] | Holm p = 1 | 369.09 | 2.70 |
| CellGemma-A-token (embedding baseline) | k-shot | 13 | 1.131 [1.082, 1.181] | Holm p = 1 | 560.18 | 3.34 |
| NG-MC | k-shot | 14 | 1.140 [1.076, 1.207] | Holm p = 1 | 412.61 | 6.92 |
| Geneformer-104M-ridge | k-shot | 15 | 1.142 [1.095, 1.192] | Holm p = 1 | 436.43 | 2.72 |
| scGPT-pancancer-ridge | k-shot | 16 | 1.145 [1.088, 1.204] | Holm p = 1 | 413.54 | 2.47 |
| scGPT-human-ridge | k-shot | 17 | 1.147 [1.098, 1.198] | Holm p = 1 | 414.30 | 2.41 |
| scPRINT-ridge | k-shot | 18 | 1.163 [1.115, 1.212] | Holm p = 1 | 414.61 | 2.23 |
| SCimilarity-ridge | k-shot | 19 | 1.171 [1.119, 1.225] | Holm p = 1 | 505.31 | 2.41 |
| DeKegel-RF | k-shot | 20 | 1.172 [1.120, 1.227] | Holm p = 1 | 402.19 | 8.39 |
| scGPT-PCA-ridge | k-shot | 21 | 1.180 [1.136, 1.225] | Holm p = 1 | 398.89 | 2.55 |
| ESM2-ridge | k-shot | 22 | 1.201 [1.135, 1.271] | Holm p = 1 | 410.77 | 1.91 |
| AE-Linear | k-shot | 23 | 1.242 [1.207, 1.278] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 24 | 1.307 [1.262, 1.354] | Holm p = 1 | 425.59 | 1.92 |
| GEARS-fitness | k-shot | 25 | 1.343 [1.338, 1.347] | Holm p = 1 | 835.38 | 18.81 |
| GenePert | k-shot | 26 | 1.429 [1.402, 1.457] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 50, Knockout

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MIN | k-shot | 1 | 0.966 [0.934, 0.998] |  | 258.65 | 1.39 |
| FS_LIN5_lam | k-shot | 1 | 0.966 [0.933, 0.999] | Holm p = 1 | 258.07 | 1.31 |
| MID | k-shot | 3 | 0.967 [0.936, 0.998] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 3 | 0.967 [0.936, 0.998] | Holm p = 1 | 719.59 | 2.55 |
| Singles-ridge | k-shot | 5 | 0.968 [0.937, 0.999] | Holm p = 1 | 295.15 | 1.42 |
| ADD | k-shot | 5 | 0.968 [0.938, 0.999] | Holm p = 1 | 258.21 | 1.38 |
| UCE-33L-ridge | k-shot | 7 | 0.973 [0.939, 1.008] | Holm p = 1 | 415.40 | 2.58 |
| Geneformer-v2-ridge | k-shot | 8 | 0.975 [0.939, 1.013] | Holm p = 1 | 415.00 | 2.58 |
| scFoundation-ridge | k-shot | 9 | 0.981 [0.952, 1.012] | Holm p = 1 | 415.68 | 2.34 |
| GeneCompass-ridge | k-shot | 10 | 0.982 [0.952, 1.013] | Holm p = 1 | 413.49 | 2.48 |
| scBIG-module-ridge | k-shot | 11 | 0.986 [0.955, 1.017] | Holm p = 1 | 369.09 | 2.70 |
| NG-MC | k-shot | 12 | 0.993 [0.958, 1.029] | Holm p = 1 | 412.61 | 6.92 |
| Geneformer-104M-ridge | k-shot | 13 | 0.996 [0.975, 1.019] | Holm p = 1 | 436.43 | 2.72 |
| scGPT-pancancer-ridge | k-shot | 14 | 0.997 [0.967, 1.027] | Holm p = 1 | 413.54 | 2.47 |
| NetProp | k-shot | 15 | 0.999 [0.999, 1.000] | Holm p = 1 | 271.36 | 10.72 |
| scGPT-human-ridge | k-shot | 16 | 1.003 [0.979, 1.027] | Holm p = 1 | 414.30 | 2.41 |
| CellGemma-A-token (embedding baseline) | k-shot | 17 | 1.006 [0.976, 1.037] | Holm p = 1 | 560.18 | 3.34 |
| scPRINT-ridge | k-shot | 18 | 1.016 [0.992, 1.041] | Holm p = 1 | 414.61 | 2.23 |
| scGPT-PCA-ridge | k-shot | 19 | 1.032 [1.011, 1.054] | Holm p = 1 | 398.89 | 2.55 |
| SCimilarity-ridge | k-shot | 20 | 1.035 [0.998, 1.073] | Holm p = 1 | 505.31 | 2.41 |
| DeKegel-RF | k-shot | 20 | 1.035 [1.015, 1.055] | Holm p = 1 | 402.19 | 8.39 |
| ESM2-ridge | k-shot | 22 | 1.051 [1.012, 1.092] | Holm p = 1 | 410.77 | 1.91 |
| AE-Linear | k-shot | 23 | 1.090 [1.076, 1.103] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 24 | 1.149 [1.118, 1.181] | Holm p = 1 | 425.59 | 1.92 |
| GEARS-fitness | k-shot | 25 | 1.212 [1.205, 1.218] | Holm p = 1 | 835.38 | 18.81 |
| GenePert | k-shot | 26 | 1.252 [1.252, 1.253] | Holm p = 1 | 795.48 | 233.98 |

#### Locked test, k = 0, Knockout

4 labs, 31 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MID | 1 | 1.000 [1.000, 1.000] |  | 350.75 | 8.98 |
| NetProp | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| Opal-v1-API-K562 | 3 | 1.065 [1.002, 1.191] | Holm p = 1 | 836.21 | 28.92 |
| ADD | 4 | 1.135 [0.594, 1.675] | Holm p = 1 | 350.35 | 8.28 |
| NG-MC | 5 | 1.140 [0.601, 1.679] | Holm p = 1 | 487.06 | 22.77 |
| MIN | 6 | 1.255 [0.779, 2.143] | Holm p = 1 | 351.06 | 8.22 |
| scGPT-PCA-ridge | 7 | 1.338 [0.997, 1.728] | Holm p = 1 | 491.12 | 18.83 |
| AE-Linear | 8 | 1.350 [0.990, 1.715] | Holm p = 1 | 635.81 | 19.78 |
| Geneformer-104M-ridge | 9 | 1.417 [1.110, 1.813] | Holm p = 1 | 528.39 | 18.08 |
| SCimilarity-ridge | 10 | 1.424 [1.155, 1.731] | Holm p = 1 | 598.80 | 14.34 |
| Singles-ridge | 11 | 1.586 [1.062, 2.320] | Holm p = 1 | 387.49 | 8.94 |
| CellGemma-A-token (embedding baseline) | 12 | 1.639 [1.422, 1.984] | Holm p = 1 | 652.75 | 13.98 |
| scBIG-module-ridge | 13 | 1.711 [1.131, 2.586] | Holm p = 1 | 461.85 | 13.89 |
| DeKegel-RF | 14 | 1.899 [1.294, 2.876] | Holm p = 1 | 495.46 | 114.06 |
| GenePT-ridge | 15 | 1.992 [1.389, 3.394] | Holm p = 1 | 518.05 | 16.77 |
| GenePert | 16 | 1.993 [1.251, 3.222] | Holm p = 1 | 887.64 | 249.22 |
| ESM2-ridge | 17 | 1.994 [1.401, 3.339] | Holm p = 1 | 505.91 | 17.05 |
| scPRINT-ridge | 18 | 2.033 [1.430, 3.321] | Holm p = 1 | 510.15 | 17.31 |
| scGPT-pancancer-ridge | 19 | 2.037 [1.470, 3.274] | Holm p = 1 | 508.79 | 17.48 |
| GEARS-fitness | 20 | 2.061 [1.197, 4.307] | Holm p = 1 | 925.56 | 42.97 |
| scGPT-human-ridge | 21 | 2.064 [1.479, 3.384] | Holm p = 1 | 510.16 | 17.02 |
| Geneformer-v2-ridge | 22 | 2.112 [1.501, 3.484] | Holm p = 1 | 510.18 | 18.09 |
| GeneCompass-ridge | 23 | 2.146 [1.510, 3.608] | Holm p = 1 | 509.44 | 18.20 |
| UCE-33L-ridge | 24 | 2.159 [1.526, 3.585] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | 25 | 2.166 [1.518, 3.632] | Holm p = 1 | 510.18 | 17.17 |

#### Locked test, k = 5, Knockout

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.688 [0.381, 1.131] |  | 350.35 | 8.28 |
| NG-MC | k-shot | 2 | 0.709 [0.384, 1.193] | Holm p = 1 | 487.06 | 22.77 |
| MID | k-shot | 3 | 0.726 [0.391, 1.153] | Holm p = 1 | 350.75 | 8.98 |
| Singles-ridge | k-shot | 4 | 0.754 [0.372, 1.206] | Holm p = 1 | 387.49 | 8.94 |
| Opal-v1-API-K562 | k-shot | 5 | 0.777 [0.400, 1.210] | Holm p = 1 | 836.21 | 28.92 |
| UCE-33L-ridge | k-shot | 6 | 0.785 [0.384, 1.242] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | k-shot | 7 | 0.794 [0.388, 1.259] | Holm p = 1 | 510.18 | 17.17 |
| Geneformer-v2-ridge | k-shot | 8 | 0.812 [0.381, 1.296] | Holm p = 1 | 510.18 | 18.09 |
| scGPT-human-ridge | k-shot | 9 | 0.841 [0.391, 1.337] | Holm p = 1 | 510.16 | 17.02 |
| scGPT-pancancer-ridge | k-shot | 10 | 0.846 [0.390, 1.366] | Holm p = 1 | 508.79 | 17.48 |
| MIN | k-shot | 11 | 0.872 [0.446, 1.380] | Holm p = 1 | 351.06 | 8.22 |
| GeneCompass-ridge | k-shot | 12 | 0.876 [0.410, 1.405] | Holm p = 1 | 509.44 | 18.20 |
| AE-Linear | k-shot | 13 | 0.892 [0.413, 1.478] | Holm p = 1 | 635.81 | 19.78 |
| ESM2-ridge | k-shot | 14 | 0.921 [0.410, 1.508] | Holm p = 1 | 505.91 | 17.05 |
| Geneformer-104M-ridge | k-shot | 15 | 0.928 [0.443, 1.493] | Holm p = 1 | 528.39 | 18.08 |
| scGPT-PCA-ridge | k-shot | 16 | 0.936 [0.455, 1.511] | Holm p = 1 | 491.12 | 18.83 |
| scPRINT-ridge | k-shot | 17 | 0.937 [0.426, 1.537] | Holm p = 1 | 510.15 | 17.31 |
| scBIG-module-ridge | k-shot | 18 | 0.942 [0.421, 1.604] | Holm p = 1 | 461.85 | 13.89 |
| SCimilarity-ridge | k-shot | 19 | 0.944 [0.452, 1.569] | Holm p = 1 | 598.80 | 14.34 |
| FS_LIN5_lam | k-shot | 20 | 0.958 [0.446, 1.567] | Holm p = 1 | 350.47 | 8.17 |
| NetProp | k-shot | 21 | 1.000 [1.000, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 1.013 [0.489, 1.725] | Holm p = 1 | 652.75 | 13.98 |
| GenePT-ridge | k-shot | 23 | 1.035 [0.458, 1.737] | Holm p = 1 | 518.05 | 16.77 |
| DeKegel-RF | k-shot | 24 | 1.256 [0.526, 2.153] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 25 | 1.376 [0.561, 2.763] | Holm p = 1 | 887.64 | 249.22 |
| GEARS-fitness | k-shot | 26 | 2.031 [0.841, 4.412] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 10, Knockout

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.622 [0.390, 0.959] |  | 350.35 | 8.28 |
| MID | k-shot | 2 | 0.631 [0.392, 0.962] | Holm p = 1 | 350.75 | 8.98 |
| Singles-ridge | k-shot | 3 | 0.633 [0.385, 0.976] | Holm p = 1 | 387.49 | 8.94 |
| NG-MC | k-shot | 4 | 0.648 [0.397, 1.029] | Holm p = 1 | 487.06 | 22.77 |
| UCE-33L-ridge | k-shot | 5 | 0.653 [0.387, 0.997] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | k-shot | 6 | 0.663 [0.389, 1.000] | Holm p = 1 | 510.18 | 17.17 |
| Opal-v1-API-K562 | k-shot | 7 | 0.679 [0.394, 1.012] | Holm p = 1 | 836.21 | 28.92 |
| Geneformer-v2-ridge | k-shot | 8 | 0.686 [0.390, 1.040] | Holm p = 1 | 510.18 | 18.09 |
| MIN | k-shot | 9 | 0.688 [0.397, 1.031] | Holm p = 1 | 351.06 | 8.22 |
| scGPT-pancancer-ridge | k-shot | 10 | 0.705 [0.379, 1.089] | Holm p = 1 | 508.79 | 17.48 |
| GeneCompass-ridge | k-shot | 11 | 0.720 [0.391, 1.085] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-human-ridge | k-shot | 11 | 0.720 [0.383, 1.087] | Holm p = 1 | 510.16 | 17.02 |
| FS_LIN5_lam | k-shot | 13 | 0.725 [0.391, 1.071] | Holm p = 1 | 350.47 | 8.17 |
| scPRINT-ridge | k-shot | 14 | 0.779 [0.391, 1.182] | Holm p = 1 | 510.15 | 17.31 |
| ESM2-ridge | k-shot | 15 | 0.793 [0.407, 1.184] | Holm p = 1 | 505.91 | 17.05 |
| AE-Linear | k-shot | 16 | 0.798 [0.418, 1.225] | Holm p = 1 | 635.81 | 19.78 |
| scGPT-PCA-ridge | k-shot | 17 | 0.819 [0.430, 1.236] | Holm p = 1 | 491.12 | 18.83 |
| Geneformer-104M-ridge | k-shot | 18 | 0.829 [0.442, 1.239] | Holm p = 1 | 528.39 | 18.08 |
| scBIG-module-ridge | k-shot | 19 | 0.840 [0.434, 1.310] | Holm p = 1 | 461.85 | 13.89 |
| SCimilarity-ridge | k-shot | 20 | 0.846 [0.431, 1.347] | Holm p = 1 | 598.80 | 14.34 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.887 [0.461, 1.434] | Holm p = 1 | 652.75 | 13.98 |
| GenePT-ridge | k-shot | 22 | 0.892 [0.446, 1.380] | Holm p = 1 | 518.05 | 16.77 |
| NetProp | k-shot | 23 | 1.000 [0.999, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| DeKegel-RF | k-shot | 24 | 1.181 [0.533, 1.993] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 25 | 1.227 [0.552, 2.318] | Holm p = 1 | 887.64 | 249.22 |
| GEARS-fitness | k-shot | 26 | 1.815 [0.728, 4.080] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 20, Knockout

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| Singles-ridge | k-shot | 1 | 0.512 [0.265, 0.841] |  | 387.49 | 8.94 |
| ADD | k-shot | 2 | 0.515 [0.265, 0.840] | Holm p = 1 | 350.35 | 8.28 |
| MID | k-shot | 3 | 0.516 [0.265, 0.842] | Holm p = 1 | 350.75 | 8.98 |
| FS_LIN5_lam | k-shot | 4 | 0.522 [0.264, 0.853] | Holm p = 1 | 350.47 | 8.17 |
| UCE-33L-ridge | k-shot | 5 | 0.526 [0.266, 0.859] | Holm p = 1 | 509.94 | 17.98 |
| MIN | k-shot | 6 | 0.533 [0.265, 0.865] | Holm p = 1 | 351.06 | 8.22 |
| NG-MC | k-shot | 7 | 0.536 [0.273, 0.894] | Holm p = 1 | 487.06 | 22.77 |
| scFoundation-ridge | k-shot | 8 | 0.537 [0.271, 0.864] | Holm p = 1 | 510.18 | 17.17 |
| Geneformer-v2-ridge | k-shot | 9 | 0.550 [0.266, 0.902] | Holm p = 1 | 510.18 | 18.09 |
| Opal-v1-API-K562 | k-shot | 10 | 0.554 [0.268, 0.890] | Holm p = 1 | 836.21 | 28.92 |
| scGPT-human-ridge | k-shot | 11 | 0.574 [0.265, 0.947] | Holm p = 1 | 510.16 | 17.02 |
| GeneCompass-ridge | k-shot | 11 | 0.574 [0.269, 0.938] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-pancancer-ridge | k-shot | 13 | 0.592 [0.268, 0.979] | Holm p = 1 | 508.79 | 17.48 |
| scPRINT-ridge | k-shot | 14 | 0.621 [0.274, 1.022] | Holm p = 1 | 510.15 | 17.31 |
| ESM2-ridge | k-shot | 15 | 0.641 [0.279, 1.050] | Holm p = 1 | 505.91 | 17.05 |
| AE-Linear | k-shot | 16 | 0.661 [0.299, 1.102] | Holm p = 1 | 635.81 | 19.78 |
| scBIG-module-ridge | k-shot | 17 | 0.676 [0.306, 1.140] | Holm p = 1 | 461.85 | 13.89 |
| SCimilarity-ridge | k-shot | 18 | 0.681 [0.298, 1.173] | Holm p = 1 | 598.80 | 14.34 |
| scGPT-PCA-ridge | k-shot | 19 | 0.683 [0.313, 1.127] | Holm p = 1 | 491.12 | 18.83 |
| Geneformer-104M-ridge | k-shot | 20 | 0.684 [0.302, 1.167] | Holm p = 1 | 528.39 | 18.08 |
| GenePT-ridge | k-shot | 21 | 0.716 [0.306, 1.239] | Holm p = 1 | 518.05 | 16.77 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 0.729 [0.325, 1.303] | Holm p = 1 | 652.75 | 13.98 |
| DeKegel-RF | k-shot | 23 | 0.928 [0.360, 1.677] | Holm p = 1 | 495.46 | 114.06 |
| NetProp | k-shot | 24 | 0.999 [0.999, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| GenePert | k-shot | 25 | 1.030 [0.392, 2.168] | Holm p = 1 | 887.64 | 249.22 |
| GEARS-fitness | k-shot | 26 | 1.457 [0.538, 3.400] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 50, Knockout

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.435 [0.212, 0.740] |  | 350.35 | 8.28 |
| Singles-ridge | k-shot | 2 | 0.436 [0.212, 0.741] | Holm p = 1 | 387.49 | 8.94 |
| MID | k-shot | 3 | 0.437 [0.213, 0.742] | Holm p = 1 | 350.75 | 8.98 |
| MIN | k-shot | 4 | 0.440 [0.213, 0.746] | Holm p = 1 | 351.06 | 8.22 |
| FS_LIN5_lam | k-shot | 5 | 0.441 [0.213, 0.747] | Holm p = 1 | 350.47 | 8.17 |
| UCE-33L-ridge | k-shot | 6 | 0.448 [0.213, 0.758] | Holm p = 1 | 509.94 | 17.98 |
| NG-MC | k-shot | 7 | 0.456 [0.218, 0.790] | Holm p = 1 | 487.06 | 22.77 |
| scFoundation-ridge | k-shot | 8 | 0.457 [0.214, 0.767] | Holm p = 1 | 510.18 | 17.17 |
| Geneformer-v2-ridge | k-shot | 9 | 0.475 [0.215, 0.804] | Holm p = 1 | 510.18 | 18.09 |
| Opal-v1-API-K562 | k-shot | 10 | 0.477 [0.217, 0.793] | Holm p = 1 | 836.21 | 28.92 |
| GeneCompass-ridge | k-shot | 11 | 0.491 [0.217, 0.830] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-human-ridge | k-shot | 12 | 0.498 [0.215, 0.847] | Holm p = 1 | 510.16 | 17.02 |
| scGPT-pancancer-ridge | k-shot | 13 | 0.502 [0.217, 0.859] | Holm p = 1 | 508.79 | 17.48 |
| scPRINT-ridge | k-shot | 14 | 0.543 [0.229, 0.913] | Holm p = 1 | 510.15 | 17.31 |
| ESM2-ridge | k-shot | 15 | 0.553 [0.230, 0.928] | Holm p = 1 | 505.91 | 17.05 |
| AE-Linear | k-shot | 16 | 0.557 [0.235, 0.961] | Holm p = 1 | 635.81 | 19.78 |
| scBIG-module-ridge | k-shot | 17 | 0.575 [0.243, 1.006] | Holm p = 1 | 461.85 | 13.89 |
| scGPT-PCA-ridge | k-shot | 18 | 0.577 [0.246, 0.987] | Holm p = 1 | 491.12 | 18.83 |
| Geneformer-104M-ridge | k-shot | 19 | 0.582 [0.244, 1.011] | Holm p = 1 | 528.39 | 18.08 |
| SCimilarity-ridge | k-shot | 20 | 0.584 [0.241, 1.034] | Holm p = 1 | 598.80 | 14.34 |
| GenePT-ridge | k-shot | 21 | 0.608 [0.244, 1.071] | Holm p = 1 | 518.05 | 16.77 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 0.615 [0.260, 1.108] | Holm p = 1 | 652.75 | 13.98 |
| DeKegel-RF | k-shot | 23 | 0.803 [0.290, 1.523] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 24 | 0.848 [0.308, 1.811] | Holm p = 1 | 887.64 | 249.22 |
| NetProp | k-shot | 25 | 0.998 [0.996, 0.999] | Holm p = 1 | 364.56 | 104.00 |
| GEARS-fitness | k-shot | 26 | 1.276 [0.470, 2.896] | Holm p = 1 | 925.56 | 42.97 |

</details>

<details>
<summary>Technology by track and budget</summary>

#### Development, k = 0, CHyMErA

1 labs, 1 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| GEARS-fitness | 1 | 0.908 [unavailable] |  | 1211.15 | 255.48 |
| MID | 2 | 1.000 [unavailable] | Holm p = 1 | 558.13 | 27.03 |
| NetProp | 2 | 1.000 [unavailable] | Holm p = 1 | 567.59 | 73.19 |
| Opal-v1-API-K562 | 2 | 1.000 [unavailable] | Holm p = 1 | 1071.80 | 33.64 |
| Singles-ridge | 5 | 1.006 [unavailable] | Holm p = 1 | 559.36 | 25.59 |
| scBIG-module-ridge | 6 | 1.031 [unavailable] | Holm p = 1 | 632.45 | 25.75 |
| MIN | 7 | 1.061 [unavailable] | Holm p = 1 | 558.55 | 26.67 |
| CellGemma-A-token (embedding baseline) | 8 | 1.090 [unavailable] | Holm p = 1 | 803.91 | 37.48 |
| ESM2-ridge | 9 | 1.116 [unavailable] | Holm p = 1 | 690.54 | 39.58 |
| scPRINT-ridge | 10 | 1.131 [unavailable] | Holm p = 1 | 691.91 | 33.52 |
| scGPT-human-ridge | 11 | 1.136 [unavailable] | Holm p = 1 | 691.59 | 42.08 |
| Geneformer-v2-ridge | 12 | 1.142 [unavailable] | Holm p = 1 | 693.59 | 40.23 |
| GeneCompass-ridge | 13 | 1.147 [unavailable] | Holm p = 1 | 692.88 | 40.02 |
| scGPT-pancancer-ridge | 14 | 1.154 [unavailable] | Holm p = 1 | 691.89 | 42.50 |
| UCE-33L-ridge | 15 | 1.156 [unavailable] | Holm p = 1 | 690.81 | 41.06 |
| GenePT-ridge | 16 | 1.158 [unavailable] | Holm p = 1 | 714.34 | 39.86 |
| scFoundation-ridge | 17 | 1.163 [unavailable] | Holm p = 1 | 692.50 | 34.69 |
| ADD | 18 | 1.250 [unavailable] | Holm p = 1 | 557.59 | 26.77 |
| SCimilarity-ridge | 19 | 1.280 [unavailable] | Holm p = 1 | 750.58 | 34.58 |
| Geneformer-104M-ridge | 20 | 1.284 [unavailable] | Holm p = 1 | 686.70 | 44.47 |
| scGPT-PCA-ridge | 21 | 1.290 [unavailable] | Holm p = 1 | 666.01 | 42.83 |
| AE-Linear | 22 | 1.333 [unavailable] | Holm p = 1 | 791.33 | 67.88 |
| NG-MC | 23 | 1.385 [unavailable] | Holm p = 1 | 641.63 | 169.44 |
| DeKegel-RF | 24 | 1.388 [unavailable] | Holm p = 1 | 705.08 | 236.80 |
| GenePert | 25 | 1.594 [unavailable] | Holm p = 1 | 2334.18 | 165.45 |

#### Development, k = 0, CRISPRi

3 labs, 3 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MIN | 1 | 0.678 [0.485, 0.898] |  | 558.55 | 26.67 |
| MID | 2 | 1.000 [1.000, 1.000] | Holm p = 1 | 558.13 | 27.03 |
| NetProp | 2 | 1.000 [1.000, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| Opal-v1-API-K562 | 4 | 1.009 [0.999, 1.027] | Holm p = 1 | 1071.80 | 33.64 |
| GEARS-fitness | 5 | 2.385 [1.197, 5.439] | Holm p = 1 | 1211.15 | 255.48 |
| CellGemma-A-token (embedding baseline) | 6 | 2.537 [2.085, 3.423] | Holm p = 1 | 803.91 | 37.48 |
| Singles-ridge | 7 | 2.761 [1.448, 4.341] | Holm p = 1 | 559.36 | 25.59 |
| scBIG-module-ridge | 8 | 2.928 [1.529, 4.362] | Holm p = 1 | 632.45 | 25.75 |
| NG-MC | 9 | 3.246 [2.384, 5.824] | Holm p = 1 | 641.63 | 169.44 |
| ADD | 10 | 3.336 [2.441, 5.930] | Holm p = 1 | 557.59 | 26.77 |
| AE-Linear | 11 | 3.585 [2.620, 6.049] | Holm p = 1 | 791.33 | 67.88 |
| SCimilarity-ridge | 12 | 3.679 [2.509, 7.048] | Holm p = 1 | 750.58 | 34.58 |
| UCE-33L-ridge | 13 | 3.719 [2.117, 6.217] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | 14 | 3.722 [2.102, 6.100] | Holm p = 1 | 692.50 | 34.69 |
| GeneCompass-ridge | 15 | 3.810 [2.111, 6.534] | Holm p = 1 | 692.88 | 40.02 |
| Geneformer-v2-ridge | 16 | 3.880 [2.142, 6.631] | Holm p = 1 | 693.59 | 40.23 |
| Geneformer-104M-ridge | 17 | 3.915 [2.637, 7.708] | Holm p = 1 | 686.70 | 44.47 |
| scGPT-human-ridge | 18 | 3.936 [2.111, 6.619] | Holm p = 1 | 691.59 | 42.08 |
| scGPT-PCA-ridge | 19 | 3.984 [2.725, 8.090] | Holm p = 1 | 666.01 | 42.83 |
| scGPT-pancancer-ridge | 20 | 3.997 [2.099, 6.640] | Holm p = 1 | 691.89 | 42.50 |
| GenePert | 21 | 4.555 [2.521, 8.866] | Holm p = 1 | 2334.18 | 165.45 |
| ESM2-ridge | 22 | 4.571 [2.179, 7.145] | Holm p = 1 | 690.54 | 39.58 |
| scPRINT-ridge | 23 | 4.789 [2.195, 8.286] | Holm p = 1 | 691.91 | 33.52 |
| GenePT-ridge | 24 | 5.782 [2.253, 9.672] | Holm p = 1 | 714.34 | 39.86 |
| DeKegel-RF | 25 | 6.380 [2.706, 11.526] | Holm p = 1 | 705.08 | 236.80 |

#### Development, k = 0, Cas12a

2 labs, 2 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MIN | 1 | 0.869 [0.776, 0.973] |  | 558.55 | 26.67 |
| UCE-33L-ridge | 2 | 0.974 [0.918, 1.033] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | 3 | 0.975 [0.932, 1.021] | Holm p = 1 | 692.50 | 34.69 |
| GeneCompass-ridge | 4 | 0.976 [0.938, 1.016] | Holm p = 1 | 692.88 | 40.02 |
| Geneformer-v2-ridge | 5 | 0.978 [0.945, 1.012] | Holm p = 1 | 693.59 | 40.23 |
| Opal-v1-API-K562 | 6 | 0.996 [0.993, 1.000] | Holm p = 1 | 1071.80 | 33.64 |
| MID | 7 | 1.000 [1.000, 1.000] | Holm p = 1 | 558.13 | 27.03 |
| NetProp | 7 | 1.000 [1.000, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| scGPT-human-ridge | 9 | 1.005 [0.974, 1.037] | Holm p = 1 | 691.59 | 42.08 |
| scGPT-pancancer-ridge | 9 | 1.005 [0.986, 1.026] | Holm p = 1 | 691.89 | 42.50 |
| scPRINT-ridge | 11 | 1.033 [1.031, 1.035] | Holm p = 1 | 691.91 | 33.52 |
| CellGemma-A-token (embedding baseline) | 12 | 1.170 [1.002, 1.367] | Holm p = 1 | 803.91 | 37.48 |
| ESM2-ridge | 13 | 1.220 [1.022, 1.456] | Holm p = 1 | 690.54 | 39.58 |
| Singles-ridge | 14 | 1.258 [0.867, 1.825] | Holm p = 1 | 559.36 | 25.59 |
| GEARS-fitness | 15 | 1.259 [0.664, 2.387] | Holm p = 1 | 1211.15 | 255.48 |
| scBIG-module-ridge | 16 | 1.270 [0.891, 1.811] | Holm p = 1 | 632.45 | 25.75 |
| GenePT-ridge | 17 | 1.341 [1.055, 1.703] | Holm p = 1 | 714.34 | 39.86 |
| ADD | 18 | 1.427 [1.148, 1.775] | Holm p = 1 | 557.59 | 26.77 |
| NG-MC | 19 | 1.443 [1.151, 1.809] | Holm p = 1 | 641.63 | 169.44 |
| Geneformer-104M-ridge | 20 | 1.448 [1.047, 2.002] | Holm p = 1 | 686.70 | 44.47 |
| scGPT-PCA-ridge | 21 | 1.455 [1.009, 2.099] | Holm p = 1 | 666.01 | 42.83 |
| SCimilarity-ridge | 22 | 1.457 [1.085, 1.955] | Holm p = 1 | 750.58 | 34.58 |
| AE-Linear | 23 | 1.533 [1.199, 1.961] | Holm p = 1 | 791.33 | 67.88 |
| GenePert | 24 | 1.700 [1.118, 2.585] | Holm p = 1 | 2334.18 | 165.45 |
| DeKegel-RF | 25 | 2.593 [0.875, 7.682] | Holm p = 1 | 705.08 | 236.80 |

#### Development, k = 0, Cas9

10 labs, 10 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| ADD | 1 | 0.925 [0.644, 1.194] |  | 557.59 | 26.77 |
| MID | 2 | 1.000 [1.000, 1.000] | Holm p = 1 | 558.13 | 27.03 |
| NetProp | 2 | 1.000 [1.000, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| Opal-v1-API-K562 | 4 | 1.018 [1.006, 1.033] | Holm p = 1 | 1071.80 | 33.64 |
| NG-MC | 5 | 1.030 [0.667, 1.463] | Holm p = 1 | 641.63 | 169.44 |
| Geneformer-104M-ridge | 6 | 1.094 [0.756, 1.372] | Holm p = 1 | 686.70 | 44.47 |
| SCimilarity-ridge | 7 | 1.129 [0.757, 1.485] | Holm p = 0.585938 | 750.58 | 34.58 |
| scGPT-PCA-ridge | 8 | 1.150 [0.777, 1.500] | Holm p = 0.585938 | 666.01 | 42.83 |
| AE-Linear | 9 | 1.189 [0.784, 1.602] | Holm p = 1 | 791.33 | 67.88 |
| CellGemma-A-token (embedding baseline) | 10 | 1.482 [1.203, 1.857] | Holm p = 1 | 803.91 | 37.48 |
| GenePert | 11 | 1.487 [0.865, 2.371] | Holm p = 1 | 2334.18 | 165.45 |
| Singles-ridge | 12 | 1.502 [0.954, 2.623] | Holm p = 1 | 559.36 | 25.59 |
| scBIG-module-ridge | 13 | 1.566 [0.984, 2.724] | Holm p = 1 | 632.45 | 25.75 |
| DeKegel-RF | 14 | 1.635 [0.871, 3.048] | Holm p = 1 | 705.08 | 236.80 |
| MIN | 15 | 1.652 [1.159, 2.432] | Holm p = 1 | 558.55 | 26.67 |
| GEARS-fitness | 16 | 1.750 [1.090, 3.152] | Holm p = 1 | 1211.15 | 255.48 |
| ESM2-ridge | 17 | 1.758 [1.244, 2.636] | Holm p = 1 | 690.54 | 39.58 |
| GenePT-ridge | 18 | 1.894 [1.239, 3.164] | Holm p = 1 | 714.34 | 39.86 |
| scFoundation-ridge | 19 | 1.907 [1.311, 2.911] | Holm p = 1 | 692.50 | 34.69 |
| GeneCompass-ridge | 20 | 1.908 [1.305, 2.936] | Holm p = 1 | 692.88 | 40.02 |
| scPRINT-ridge | 21 | 1.917 [1.259, 3.227] | Holm p = 1 | 691.91 | 33.52 |
| UCE-33L-ridge | 22 | 1.922 [1.320, 2.946] | Holm p = 1 | 690.81 | 41.06 |
| Geneformer-v2-ridge | 23 | 1.943 [1.312, 3.042] | Holm p = 1 | 693.59 | 40.23 |
| scGPT-human-ridge | 24 | 1.946 [1.318, 3.069] | Holm p = 1 | 691.59 | 42.08 |
| scGPT-pancancer-ridge | 25 | 1.952 [1.321, 3.081] | Holm p = 1 | 691.89 | 42.50 |

#### Development, k = 0, paired Cas9

1 labs, 1 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MIN | 1 | 0.641 [unavailable] |  | 558.55 | 26.67 |
| scFoundation-ridge | 2 | 0.735 [unavailable] | Holm p = 1 | 692.50 | 34.69 |
| GeneCompass-ridge | 3 | 0.754 [unavailable] | Holm p = 1 | 692.88 | 40.02 |
| UCE-33L-ridge | 4 | 0.796 [unavailable] | Holm p = 1 | 690.81 | 41.06 |
| scGPT-human-ridge | 5 | 0.849 [unavailable] | Holm p = 1 | 691.59 | 42.08 |
| scGPT-pancancer-ridge | 6 | 0.877 [unavailable] | Holm p = 1 | 691.89 | 42.50 |
| MID | 7 | 1.000 [unavailable] | Holm p = 1 | 558.13 | 27.03 |
| NetProp | 7 | 1.000 [unavailable] | Holm p = 1 | 567.59 | 73.19 |
| Opal-v1-API-K562 | 7 | 1.000 [unavailable] | Holm p = 1 | 1071.80 | 33.64 |
| Geneformer-v2-ridge | 10 | 1.045 [unavailable] | Holm p = 1 | 693.59 | 40.23 |
| scPRINT-ridge | 11 | 1.248 [unavailable] | Holm p = 1 | 691.91 | 33.52 |
| ESM2-ridge | 12 | 1.388 [unavailable] | Holm p = 1 | 690.54 | 39.58 |
| GenePT-ridge | 13 | 1.711 [unavailable] | Holm p = 1 | 714.34 | 39.86 |
| CellGemma-A-token (embedding baseline) | 14 | 1.845 [unavailable] | Holm p = 1 | 803.91 | 37.48 |
| ADD | 15 | 2.501 [unavailable] | Holm p = 1 | 557.59 | 26.77 |
| NG-MC | 16 | 2.755 [unavailable] | Holm p = 1 | 641.63 | 169.44 |
| Singles-ridge | 17 | 2.770 [unavailable] | Holm p = 1 | 559.36 | 25.59 |
| Geneformer-104M-ridge | 18 | 2.846 [unavailable] | Holm p = 1 | 686.70 | 44.47 |
| SCimilarity-ridge | 19 | 2.916 [unavailable] | Holm p = 1 | 750.58 | 34.58 |
| scBIG-module-ridge | 20 | 2.927 [unavailable] | Holm p = 1 | 632.45 | 25.75 |
| scGPT-PCA-ridge | 21 | 3.061 [unavailable] | Holm p = 1 | 666.01 | 42.83 |
| AE-Linear | 22 | 4.427 [unavailable] | Holm p = 1 | 791.33 | 67.88 |
| DeKegel-RF | 23 | 5.996 [unavailable] | Holm p = 1 | 705.08 | 236.80 |
| GenePert | 24 | 6.005 [unavailable] | Holm p = 1 | 2334.18 | 165.45 |
| GEARS-fitness | 25 | 7.051 [unavailable] | Holm p = 1 | 1211.15 | 255.48 |

#### Development, k = 5, CHyMErA

1 labs, 1 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [unavailable] |  | 567.59 | 73.19 |
| GEARS-fitness | k-shot | 2 | 1.240 [unavailable] | Holm p = 1 | 1211.15 | 255.48 |
| MIN | k-shot | 3 | 1.386 [unavailable] | Holm p = 1 | 558.55 | 26.67 |
| CellGemma-A-token (embedding baseline) | k-shot | 4 | 1.397 [unavailable] | Holm p = 1 | 803.91 | 37.48 |
| MID | k-shot | 5 | 1.404 [unavailable] | Holm p = 1 | 558.13 | 27.03 |
| Opal-v1-API-K562 | k-shot | 5 | 1.404 [unavailable] | Holm p = 1 | 1071.80 | 33.64 |
| DeKegel-RF | k-shot | 7 | 1.445 [unavailable] | Holm p = 1 | 705.08 | 236.80 |
| ADD | k-shot | 8 | 1.468 [unavailable] | Holm p = 1 | 557.59 | 26.77 |
| scGPT-PCA-ridge | k-shot | 9 | 1.473 [unavailable] | Holm p = 1 | 666.01 | 42.83 |
| FS_LIN5_lam | k-shot | 10 | 1.494 [unavailable] | Holm p = 1 | 558.29 | 26.88 |
| Geneformer-104M-ridge | k-shot | 11 | 1.511 [unavailable] | Holm p = 1 | 686.70 | 44.47 |
| Singles-ridge | k-shot | 12 | 1.533 [unavailable] | Holm p = 1 | 559.36 | 25.59 |
| GeneCompass-ridge | k-shot | 13 | 1.541 [unavailable] | Holm p = 1 | 692.88 | 40.02 |
| scBIG-module-ridge | k-shot | 14 | 1.542 [unavailable] | Holm p = 1 | 632.45 | 25.75 |
| SCimilarity-ridge | k-shot | 15 | 1.543 [unavailable] | Holm p = 1 | 750.58 | 34.58 |
| Geneformer-v2-ridge | k-shot | 16 | 1.548 [unavailable] | Holm p = 1 | 693.59 | 40.23 |
| UCE-33L-ridge | k-shot | 17 | 1.579 [unavailable] | Holm p = 1 | 690.81 | 41.06 |
| scGPT-human-ridge | k-shot | 17 | 1.579 [unavailable] | Holm p = 1 | 691.59 | 42.08 |
| AE-Linear | k-shot | 19 | 1.590 [unavailable] | Holm p = 1 | 791.33 | 67.88 |
| NG-MC | k-shot | 20 | 1.593 [unavailable] | Holm p = 1 | 641.63 | 169.44 |
| scFoundation-ridge | k-shot | 21 | 1.598 [unavailable] | Holm p = 1 | 692.50 | 34.69 |
| scGPT-pancancer-ridge | k-shot | 22 | 1.647 [unavailable] | Holm p = 1 | 691.89 | 42.50 |
| scPRINT-ridge | k-shot | 23 | 1.674 [unavailable] | Holm p = 1 | 691.91 | 33.52 |
| ESM2-ridge | k-shot | 24 | 1.738 [unavailable] | Holm p = 1 | 690.54 | 39.58 |
| GenePT-ridge | k-shot | 25 | 1.775 [unavailable] | Holm p = 1 | 714.34 | 39.86 |
| GenePert | k-shot | 26 | 1.898 [unavailable] | Holm p = 1 | 2334.18 | 165.45 |

#### Development, k = 5, CRISPRi

3 labs, 3 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MIN | k-shot | 1 | 0.666 [0.379, 0.949] |  | 558.55 | 26.67 |
| MID | k-shot | 2 | 0.687 [0.364, 1.135] | Holm p = 1 | 558.13 | 27.03 |
| FS_LIN5_lam | k-shot | 3 | 0.721 [0.393, 1.282] | Holm p = 1 | 558.29 | 26.88 |
| Opal-v1-API-K562 | k-shot | 4 | 0.737 [0.364, 1.159] | Holm p = 1 | 1071.80 | 33.64 |
| Singles-ridge | k-shot | 5 | 0.834 [0.406, 1.918] | Holm p = 1 | 559.36 | 25.59 |
| ADD | k-shot | 6 | 0.849 [0.411, 1.935] | Holm p = 1 | 557.59 | 26.77 |
| NG-MC | k-shot | 7 | 0.928 [0.450, 2.177] | Holm p = 1 | 641.63 | 169.44 |
| UCE-33L-ridge | k-shot | 8 | 0.938 [0.548, 2.069] | Holm p = 1 | 690.81 | 41.06 |
| AE-Linear | k-shot | 9 | 0.969 [0.496, 2.242] | Holm p = 1 | 791.33 | 67.88 |
| GeneCompass-ridge | k-shot | 10 | 0.970 [0.538, 2.342] | Holm p = 1 | 692.88 | 40.02 |
| scFoundation-ridge | k-shot | 11 | 0.995 [0.623, 2.157] | Holm p = 1 | 692.50 | 34.69 |
| NetProp | k-shot | 12 | 1.000 [0.999, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| scGPT-human-ridge | k-shot | 12 | 1.000 [0.610, 2.207] | Holm p = 1 | 691.59 | 42.08 |
| Geneformer-104M-ridge | k-shot | 14 | 1.002 [0.525, 2.364] | Holm p = 1 | 686.70 | 44.47 |
| Geneformer-v2-ridge | k-shot | 15 | 1.018 [0.598, 2.357] | Holm p = 1 | 693.59 | 40.23 |
| scBIG-module-ridge | k-shot | 16 | 1.030 [0.571, 2.366] | Holm p = 1 | 632.45 | 25.75 |
| SCimilarity-ridge | k-shot | 17 | 1.058 [0.641, 2.365] | Holm p = 1 | 750.58 | 34.58 |
| scGPT-PCA-ridge | k-shot | 18 | 1.111 [0.709, 2.334] | Holm p = 1 | 666.01 | 42.83 |
| scGPT-pancancer-ridge | k-shot | 19 | 1.123 [0.732, 2.589] | Holm p = 1 | 691.89 | 42.50 |
| scPRINT-ridge | k-shot | 20 | 1.185 [0.744, 2.559] | Holm p = 1 | 691.91 | 33.52 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 1.219 [0.754, 2.912] | Holm p = 1 | 803.91 | 37.48 |
| ESM2-ridge | k-shot | 22 | 1.225 [0.790, 2.797] | Holm p = 1 | 690.54 | 39.58 |
| GenePT-ridge | k-shot | 23 | 1.296 [0.783, 2.883] | Holm p = 1 | 714.34 | 39.86 |
| GenePert | k-shot | 24 | 1.421 [0.868, 3.504] | Holm p = 1 | 2334.18 | 165.45 |
| GEARS-fitness | k-shot | 25 | 1.922 [1.125, 4.397] | Holm p = 1 | 1211.15 | 255.48 |
| DeKegel-RF | k-shot | 26 | 1.923 [0.795, 7.160] | Holm p = 1 | 705.08 | 236.80 |

#### Development, k = 5, Cas12a

2 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 567.59 | 73.19 |
| MID | k-shot | 2 | 1.012 [0.996, 1.029] | Holm p = 1 | 558.13 | 27.03 |
| MIN | k-shot | 3 | 1.014 [0.982, 1.047] | Holm p = 1 | 558.55 | 26.67 |
| Opal-v1-API-K562 | k-shot | 4 | 1.017 [1.004, 1.029] | Holm p = 1 | 1071.80 | 33.64 |
| FS_LIN5_lam | k-shot | 5 | 1.076 [1.032, 1.121] | Holm p = 1 | 558.29 | 26.88 |
| ADD | k-shot | 6 | 1.081 [1.040, 1.124] | Holm p = 1 | 557.59 | 26.77 |
| Geneformer-v2-ridge | k-shot | 7 | 1.082 [1.026, 1.140] | Holm p = 1 | 693.59 | 40.23 |
| Singles-ridge | k-shot | 8 | 1.085 [1.045, 1.127] | Holm p = 1 | 559.36 | 25.59 |
| GeneCompass-ridge | k-shot | 9 | 1.092 [1.058, 1.126] | Holm p = 1 | 692.88 | 40.02 |
| scFoundation-ridge | k-shot | 10 | 1.106 [1.047, 1.170] | Holm p = 1 | 692.50 | 34.69 |
| UCE-33L-ridge | k-shot | 11 | 1.107 [1.059, 1.157] | Holm p = 1 | 690.81 | 41.06 |
| CellGemma-A-token (embedding baseline) | k-shot | 12 | 1.124 [1.014, 1.247] | Holm p = 1 | 803.91 | 37.48 |
| scBIG-module-ridge | k-shot | 13 | 1.137 [1.081, 1.195] | Holm p = 1 | 632.45 | 25.75 |
| scGPT-human-ridge | k-shot | 14 | 1.140 [1.081, 1.203] | Holm p = 1 | 691.59 | 42.08 |
| Geneformer-104M-ridge | k-shot | 15 | 1.147 [1.037, 1.269] | Holm p = 1 | 686.70 | 44.47 |
| SCimilarity-ridge | k-shot | 16 | 1.149 [1.066, 1.238] | Holm p = 1 | 750.58 | 34.58 |
| scGPT-pancancer-ridge | k-shot | 16 | 1.149 [1.079, 1.224] | Holm p = 1 | 691.89 | 42.50 |
| NG-MC | k-shot | 18 | 1.155 [1.117, 1.194] | Holm p = 1 | 641.63 | 169.44 |
| scGPT-PCA-ridge | k-shot | 19 | 1.163 [1.076, 1.258] | Holm p = 1 | 666.01 | 42.83 |
| scPRINT-ridge | k-shot | 20 | 1.173 [1.082, 1.272] | Holm p = 1 | 691.91 | 33.52 |
| AE-Linear | k-shot | 21 | 1.190 [1.084, 1.306] | Holm p = 1 | 791.33 | 67.88 |
| GEARS-fitness | k-shot | 22 | 1.234 [0.840, 1.812] | Holm p = 1 | 1211.15 | 255.48 |
| ESM2-ridge | k-shot | 23 | 1.275 [1.185, 1.372] | Holm p = 1 | 690.54 | 39.58 |
| GenePT-ridge | k-shot | 24 | 1.393 [1.259, 1.542] | Holm p = 1 | 714.34 | 39.86 |
| GenePert | k-shot | 25 | 1.587 [1.345, 1.873] | Holm p = 1 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 26 | 2.160 [0.978, 4.769] | Holm p = 1 | 705.08 | 236.80 |

#### Development, k = 5, Cas9

10 labs, 10 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.990 [0.726, 1.366] |  | 557.59 | 26.77 |
| NetProp | k-shot | 2 | 0.999 [0.999, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| MID | k-shot | 3 | 1.003 [0.728, 1.374] | Holm p = 1 | 558.13 | 27.03 |
| Singles-ridge | k-shot | 4 | 1.018 [0.752, 1.389] | Holm p = 1 | 559.36 | 25.59 |
| Opal-v1-API-K562 | k-shot | 5 | 1.024 [0.751, 1.391] | Holm p = 1 | 1071.80 | 33.64 |
| UCE-33L-ridge | k-shot | 6 | 1.070 [0.784, 1.461] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 7 | 1.073 [0.789, 1.460] | Holm p = 1 | 692.50 | 34.69 |
| scBIG-module-ridge | k-shot | 8 | 1.097 [0.806, 1.496] | Holm p = 1 | 632.45 | 25.75 |
| GeneCompass-ridge | k-shot | 9 | 1.115 [0.819, 1.516] | Holm p = 1 | 692.88 | 40.02 |
| MIN | k-shot | 10 | 1.138 [0.810, 1.560] | Holm p = 1 | 558.55 | 26.67 |
| Geneformer-v2-ridge | k-shot | 11 | 1.147 [0.831, 1.580] | Holm p = 1 | 693.59 | 40.23 |
| scGPT-pancancer-ridge | k-shot | 12 | 1.153 [0.828, 1.598] | Holm p = 1 | 691.89 | 42.50 |
| NG-MC | k-shot | 13 | 1.154 [0.790, 1.679] | Holm p = 1 | 641.63 | 169.44 |
| scGPT-human-ridge | k-shot | 14 | 1.176 [0.839, 1.629] | Holm p = 1 | 691.59 | 42.08 |
| Geneformer-104M-ridge | k-shot | 15 | 1.212 [0.860, 1.631] | Holm p = 0.634766 | 686.70 | 44.47 |
| ESM2-ridge | k-shot | 16 | 1.237 [0.870, 1.715] | Holm p = 1 | 690.54 | 39.58 |
| FS_LIN5_lam | k-shot | 17 | 1.240 [0.894, 1.712] | Holm p = 1 | 558.29 | 26.88 |
| scPRINT-ridge | k-shot | 18 | 1.246 [0.877, 1.753] | Holm p = 0.634766 | 691.91 | 33.52 |
| CellGemma-A-token (embedding baseline) | k-shot | 19 | 1.269 [0.858, 1.835] | Holm p = 1 | 803.91 | 37.48 |
| scGPT-PCA-ridge | k-shot | 20 | 1.276 [0.903, 1.743] | Holm p = 1 | 666.01 | 42.83 |
| AE-Linear | k-shot | 21 | 1.288 [0.962, 1.746] | Holm p = 1 | 791.33 | 67.88 |
| SCimilarity-ridge | k-shot | 22 | 1.289 [0.926, 1.767] | Holm p = 0.634766 | 750.58 | 34.58 |
| GenePT-ridge | k-shot | 23 | 1.309 [0.904, 1.840] | Holm p = 0.634766 | 714.34 | 39.86 |
| DeKegel-RF | k-shot | 24 | 1.607 [1.002, 2.519] | Holm p = 0.634766 | 705.08 | 236.80 |
| GenePert | k-shot | 25 | 1.666 [1.137, 2.470] | Holm p = 1 | 2334.18 | 165.45 |
| GEARS-fitness | k-shot | 26 | 1.951 [1.231, 3.404] | Holm p = 1 | 1211.15 | 255.48 |

#### Development, k = 5, paired Cas9

1 labs, 1 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.037 [unavailable] |  | 557.59 | 26.77 |
| MID | k-shot | 2 | 0.058 [unavailable] | Holm p = 1 | 558.13 | 27.03 |
| Opal-v1-API-K562 | k-shot | 2 | 0.058 [unavailable] | Holm p = 1 | 1071.80 | 33.64 |
| Singles-ridge | k-shot | 4 | 0.087 [unavailable] | Holm p = 1 | 559.36 | 25.59 |
| UCE-33L-ridge | k-shot | 5 | 0.093 [unavailable] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 5 | 0.093 [unavailable] | Holm p = 1 | 692.50 | 34.69 |
| scBIG-module-ridge | k-shot | 7 | 0.112 [unavailable] | Holm p = 1 | 632.45 | 25.75 |
| Geneformer-v2-ridge | k-shot | 7 | 0.112 [unavailable] | Holm p = 1 | 693.59 | 40.23 |
| Geneformer-104M-ridge | k-shot | 9 | 0.115 [unavailable] | Holm p = 1 | 686.70 | 44.47 |
| FS_LIN5_lam | k-shot | 10 | 0.118 [unavailable] | Holm p = 1 | 558.29 | 26.88 |
| MIN | k-shot | 11 | 0.126 [unavailable] | Holm p = 1 | 558.55 | 26.67 |
| scGPT-pancancer-ridge | k-shot | 12 | 0.130 [unavailable] | Holm p = 1 | 691.89 | 42.50 |
| SCimilarity-ridge | k-shot | 13 | 0.132 [unavailable] | Holm p = 1 | 750.58 | 34.58 |
| GeneCompass-ridge | k-shot | 14 | 0.136 [unavailable] | Holm p = 1 | 692.88 | 40.02 |
| scGPT-human-ridge | k-shot | 15 | 0.143 [unavailable] | Holm p = 1 | 691.59 | 42.08 |
| NG-MC | k-shot | 16 | 0.148 [unavailable] | Holm p = 1 | 641.63 | 169.44 |
| ESM2-ridge | k-shot | 17 | 0.164 [unavailable] | Holm p = 1 | 690.54 | 39.58 |
| scPRINT-ridge | k-shot | 18 | 0.172 [unavailable] | Holm p = 1 | 691.91 | 33.52 |
| scGPT-PCA-ridge | k-shot | 19 | 0.245 [unavailable] | Holm p = 1 | 666.01 | 42.83 |
| AE-Linear | k-shot | 20 | 0.251 [unavailable] | Holm p = 1 | 791.33 | 67.88 |
| GenePT-ridge | k-shot | 21 | 0.263 [unavailable] | Holm p = 1 | 714.34 | 39.86 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 0.289 [unavailable] | Holm p = 1 | 803.91 | 37.48 |
| GenePert | k-shot | 23 | 0.612 [unavailable] | Holm p = 1 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 24 | 0.724 [unavailable] | Holm p = 1 | 705.08 | 236.80 |
| NetProp | k-shot | 25 | 0.988 [unavailable] | Holm p = 1 | 567.59 | 73.19 |
| GEARS-fitness | k-shot | 26 | 1.729 [unavailable] | Holm p = 1 | 1211.15 | 255.48 |

#### Development, k = 10, CHyMErA

1 labs, 1 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [unavailable] |  | 567.59 | 73.19 |
| GEARS-fitness | k-shot | 2 | 1.154 [unavailable] | Holm p = 1 | 1211.15 | 255.48 |
| CellGemma-A-token (embedding baseline) | k-shot | 3 | 1.205 [unavailable] | Holm p = 1 | 803.91 | 37.48 |
| GeneCompass-ridge | k-shot | 4 | 1.215 [unavailable] | Holm p = 1 | 692.88 | 40.02 |
| Singles-ridge | k-shot | 5 | 1.223 [unavailable] | Holm p = 1 | 559.36 | 25.59 |
| scFoundation-ridge | k-shot | 6 | 1.227 [unavailable] | Holm p = 1 | 692.50 | 34.69 |
| UCE-33L-ridge | k-shot | 7 | 1.230 [unavailable] | Holm p = 1 | 690.81 | 41.06 |
| scBIG-module-ridge | k-shot | 8 | 1.231 [unavailable] | Holm p = 1 | 632.45 | 25.75 |
| Geneformer-v2-ridge | k-shot | 9 | 1.232 [unavailable] | Holm p = 1 | 693.59 | 40.23 |
| ADD | k-shot | 10 | 1.238 [unavailable] | Holm p = 1 | 557.59 | 26.77 |
| FS_LIN5_lam | k-shot | 11 | 1.240 [unavailable] | Holm p = 1 | 558.29 | 26.88 |
| MID | k-shot | 12 | 1.259 [unavailable] | Holm p = 1 | 558.13 | 27.03 |
| Opal-v1-API-K562 | k-shot | 12 | 1.259 [unavailable] | Holm p = 1 | 1071.80 | 33.64 |
| scGPT-pancancer-ridge | k-shot | 14 | 1.262 [unavailable] | Holm p = 1 | 691.89 | 42.50 |
| scGPT-human-ridge | k-shot | 15 | 1.278 [unavailable] | Holm p = 1 | 691.59 | 42.08 |
| MIN | k-shot | 16 | 1.289 [unavailable] | Holm p = 1 | 558.55 | 26.67 |
| DeKegel-RF | k-shot | 17 | 1.292 [unavailable] | Holm p = 1 | 705.08 | 236.80 |
| SCimilarity-ridge | k-shot | 18 | 1.295 [unavailable] | Holm p = 1 | 750.58 | 34.58 |
| Geneformer-104M-ridge | k-shot | 19 | 1.298 [unavailable] | Holm p = 1 | 686.70 | 44.47 |
| scGPT-PCA-ridge | k-shot | 20 | 1.300 [unavailable] | Holm p = 1 | 666.01 | 42.83 |
| scPRINT-ridge | k-shot | 21 | 1.311 [unavailable] | Holm p = 1 | 691.91 | 33.52 |
| AE-Linear | k-shot | 22 | 1.331 [unavailable] | Holm p = 1 | 791.33 | 67.88 |
| ESM2-ridge | k-shot | 23 | 1.366 [unavailable] | Holm p = 1 | 690.54 | 39.58 |
| NG-MC | k-shot | 24 | 1.384 [unavailable] | Holm p = 1 | 641.63 | 169.44 |
| GenePT-ridge | k-shot | 25 | 1.413 [unavailable] | Holm p = 1 | 714.34 | 39.86 |
| GenePert | k-shot | 26 | 1.528 [unavailable] | Holm p = 1 | 2334.18 | 165.45 |

#### Development, k = 10, CRISPRi

3 labs, 3 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| FS_LIN5_lam | k-shot | 1 | 0.559 [0.364, 0.836] |  | 558.29 | 26.88 |
| MIN | k-shot | 2 | 0.576 [0.370, 0.893] | Holm p = 1 | 558.55 | 26.67 |
| MID | k-shot | 3 | 0.584 [0.353, 0.982] | Holm p = 1 | 558.13 | 27.03 |
| Opal-v1-API-K562 | k-shot | 4 | 0.612 [0.353, 1.039] | Holm p = 1 | 1071.80 | 33.64 |
| Singles-ridge | k-shot | 5 | 0.622 [0.354, 1.188] | Holm p = 1 | 559.36 | 25.59 |
| ADD | k-shot | 6 | 0.627 [0.349, 1.226] | Holm p = 1 | 557.59 | 26.77 |
| NG-MC | k-shot | 7 | 0.689 [0.413, 1.354] | Holm p = 1 | 641.63 | 169.44 |
| AE-Linear | k-shot | 8 | 0.733 [0.444, 1.424] | Holm p = 1 | 791.33 | 67.88 |
| UCE-33L-ridge | k-shot | 9 | 0.753 [0.505, 1.475] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 10 | 0.775 [0.536, 1.519] | Holm p = 1 | 692.50 | 34.69 |
| Geneformer-104M-ridge | k-shot | 11 | 0.778 [0.468, 1.677] | Holm p = 1 | 686.70 | 44.47 |
| GeneCompass-ridge | k-shot | 12 | 0.788 [0.517, 1.635] | Holm p = 1 | 692.88 | 40.02 |
| Geneformer-v2-ridge | k-shot | 13 | 0.801 [0.534, 1.654] | Holm p = 1 | 693.59 | 40.23 |
| scBIG-module-ridge | k-shot | 14 | 0.806 [0.548, 1.633] | Holm p = 1 | 632.45 | 25.75 |
| SCimilarity-ridge | k-shot | 15 | 0.807 [0.565, 1.568] | Holm p = 1 | 750.58 | 34.58 |
| scGPT-human-ridge | k-shot | 16 | 0.823 [0.572, 1.689] | Holm p = 1 | 691.59 | 42.08 |
| scGPT-PCA-ridge | k-shot | 17 | 0.917 [0.630, 1.824] | Holm p = 1 | 666.01 | 42.83 |
| scGPT-pancancer-ridge | k-shot | 18 | 0.930 [0.577, 2.057] | Holm p = 1 | 691.89 | 42.50 |
| CellGemma-A-token (embedding baseline) | k-shot | 19 | 0.945 [0.638, 1.986] | Holm p = 1 | 803.91 | 37.48 |
| scPRINT-ridge | k-shot | 20 | 0.947 [0.586, 1.943] | Holm p = 1 | 691.91 | 33.52 |
| NetProp | k-shot | 21 | 0.999 [0.998, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| GenePT-ridge | k-shot | 22 | 1.042 [0.586, 2.348] | Holm p = 1 | 714.34 | 39.86 |
| ESM2-ridge | k-shot | 23 | 1.046 [0.600, 2.327] | Holm p = 1 | 690.54 | 39.58 |
| GenePert | k-shot | 24 | 1.108 [0.658, 2.479] | Holm p = 1 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 1.678 [0.747, 6.436] | Holm p = 1 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.801 [0.941, 4.446] | Holm p = 1 | 1211.15 | 255.48 |

#### Development, k = 10, Cas12a

2 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 567.59 | 73.19 |
| MIN | k-shot | 2 | 1.013 [0.809, 1.268] | Holm p = 1 | 558.55 | 26.67 |
| MID | k-shot | 3 | 1.029 [0.832, 1.274] | Holm p = 1 | 558.13 | 27.03 |
| Opal-v1-API-K562 | k-shot | 4 | 1.034 [0.839, 1.274] | Holm p = 1 | 1071.80 | 33.64 |
| FS_LIN5_lam | k-shot | 5 | 1.036 [0.842, 1.275] | Holm p = 1 | 558.29 | 26.88 |
| GeneCompass-ridge | k-shot | 6 | 1.052 [0.863, 1.283] | Holm p = 1 | 692.88 | 40.02 |
| Singles-ridge | k-shot | 7 | 1.054 [0.864, 1.287] | Holm p = 1 | 559.36 | 25.59 |
| ADD | k-shot | 8 | 1.061 [0.875, 1.288] | Holm p = 1 | 557.59 | 26.77 |
| Geneformer-v2-ridge | k-shot | 9 | 1.065 [0.882, 1.285] | Holm p = 1 | 693.59 | 40.23 |
| UCE-33L-ridge | k-shot | 10 | 1.067 [0.885, 1.285] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 11 | 1.075 [0.889, 1.300] | Holm p = 1 | 692.50 | 34.69 |
| Geneformer-104M-ridge | k-shot | 12 | 1.082 [0.920, 1.273] | Holm p = 1 | 686.70 | 44.47 |
| scGPT-human-ridge | k-shot | 13 | 1.084 [0.885, 1.328] | Holm p = 1 | 691.59 | 42.08 |
| scGPT-pancancer-ridge | k-shot | 14 | 1.110 [0.922, 1.337] | Holm p = 1 | 691.89 | 42.50 |
| CellGemma-A-token (embedding baseline) | k-shot | 15 | 1.119 [0.999, 1.254] | Holm p = 1 | 803.91 | 37.48 |
| NG-MC | k-shot | 16 | 1.124 [0.967, 1.307] | Holm p = 1 | 641.63 | 169.44 |
| SCimilarity-ridge | k-shot | 17 | 1.134 [0.991, 1.299] | Holm p = 1 | 750.58 | 34.58 |
| scBIG-module-ridge | k-shot | 18 | 1.135 [0.953, 1.353] | Holm p = 1 | 632.45 | 25.75 |
| scPRINT-ridge | k-shot | 19 | 1.144 [0.951, 1.376] | Holm p = 1 | 691.91 | 33.52 |
| scGPT-PCA-ridge | k-shot | 20 | 1.157 [1.046, 1.279] | Holm p = 1 | 666.01 | 42.83 |
| AE-Linear | k-shot | 21 | 1.180 [1.038, 1.342] | Holm p = 1 | 791.33 | 67.88 |
| GEARS-fitness | k-shot | 22 | 1.236 [0.949, 1.611] | Holm p = 1 | 1211.15 | 255.48 |
| ESM2-ridge | k-shot | 23 | 1.286 [1.140, 1.451] | Holm p = 1 | 690.54 | 39.58 |
| GenePT-ridge | k-shot | 24 | 1.367 [1.251, 1.493] | Holm p = 1 | 714.34 | 39.86 |
| GenePert | k-shot | 25 | 1.540 [1.479, 1.604] | Holm p = 1 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 26 | 2.356 [1.177, 4.715] | Holm p = 1 | 705.08 | 236.80 |

#### Development, k = 10, Cas9

10 labs, 10 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.801 [0.636, 0.966] |  | 557.59 | 26.77 |
| MID | k-shot | 2 | 0.813 [0.640, 0.982] | Holm p = 1 | 558.13 | 27.03 |
| Singles-ridge | k-shot | 3 | 0.815 [0.651, 0.969] | Holm p = 1 | 559.36 | 25.59 |
| UCE-33L-ridge | k-shot | 4 | 0.834 [0.672, 0.990] | Holm p = 1 | 690.81 | 41.06 |
| Opal-v1-API-K562 | k-shot | 5 | 0.841 [0.664, 1.010] | Holm p = 1 | 1071.80 | 33.64 |
| scFoundation-ridge | k-shot | 6 | 0.847 [0.679, 1.004] | Holm p = 1 | 692.50 | 34.69 |
| MIN | k-shot | 7 | 0.862 [0.669, 1.047] | Holm p = 1 | 558.55 | 26.67 |
| scBIG-module-ridge | k-shot | 8 | 0.874 [0.691, 1.054] | Holm p = 1 | 632.45 | 25.75 |
| FS_LIN5_lam | k-shot | 9 | 0.885 [0.701, 1.072] | Holm p = 1 | 558.29 | 26.88 |
| GeneCompass-ridge | k-shot | 10 | 0.900 [0.706, 1.091] | Holm p = 1 | 692.88 | 40.02 |
| Geneformer-v2-ridge | k-shot | 11 | 0.905 [0.705, 1.116] | Holm p = 1 | 693.59 | 40.23 |
| scGPT-pancancer-ridge | k-shot | 12 | 0.930 [0.718, 1.155] | Holm p = 0.634766 | 691.89 | 42.50 |
| scGPT-human-ridge | k-shot | 13 | 0.933 [0.716, 1.182] | Holm p = 1 | 691.59 | 42.08 |
| NG-MC | k-shot | 14 | 0.948 [0.695, 1.283] | Holm p = 1 | 641.63 | 169.44 |
| Geneformer-104M-ridge | k-shot | 15 | 0.983 [0.736, 1.246] | Holm p = 0.634766 | 686.70 | 44.47 |
| ESM2-ridge | k-shot | 16 | 0.994 [0.748, 1.270] | Holm p = 1 | 690.54 | 39.58 |
| scPRINT-ridge | k-shot | 17 | 0.998 [0.752, 1.304] | Holm p = 1 | 691.91 | 33.52 |
| NetProp | k-shot | 17 | 0.998 [0.996, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| CellGemma-A-token (embedding baseline) | k-shot | 19 | 1.034 [0.740, 1.454] | Holm p = 1 | 803.91 | 37.48 |
| AE-Linear | k-shot | 20 | 1.041 [0.798, 1.324] | Holm p = 0.634766 | 791.33 | 67.88 |
| GenePT-ridge | k-shot | 21 | 1.042 [0.760, 1.381] | Holm p = 1 | 714.34 | 39.86 |
| scGPT-PCA-ridge | k-shot | 22 | 1.043 [0.779, 1.368] | Holm p = 0.634766 | 666.01 | 42.83 |
| SCimilarity-ridge | k-shot | 23 | 1.047 [0.779, 1.375] | Holm p = 1 | 750.58 | 34.58 |
| DeKegel-RF | k-shot | 24 | 1.320 [0.875, 2.118] | Holm p = 1 | 705.08 | 236.80 |
| GenePert | k-shot | 25 | 1.353 [0.947, 2.000] | Holm p = 1 | 2334.18 | 165.45 |
| GEARS-fitness | k-shot | 26 | 1.522 [0.968, 2.619] | Holm p = 1 | 1211.15 | 255.48 |

#### Development, k = 10, paired Cas9

1 labs, 1 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.028 [unavailable] |  | 557.59 | 26.77 |
| Singles-ridge | k-shot | 2 | 0.035 [unavailable] | Holm p = 1 | 559.36 | 25.59 |
| MID | k-shot | 3 | 0.037 [unavailable] | Holm p = 1 | 558.13 | 27.03 |
| Opal-v1-API-K562 | k-shot | 3 | 0.037 [unavailable] | Holm p = 1 | 1071.80 | 33.64 |
| UCE-33L-ridge | k-shot | 5 | 0.043 [unavailable] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 6 | 0.046 [unavailable] | Holm p = 1 | 692.50 | 34.69 |
| MIN | k-shot | 7 | 0.058 [unavailable] | Holm p = 1 | 558.55 | 26.67 |
| Geneformer-v2-ridge | k-shot | 8 | 0.059 [unavailable] | Holm p = 1 | 693.59 | 40.23 |
| FS_LIN5_lam | k-shot | 9 | 0.060 [unavailable] | Holm p = 1 | 558.29 | 26.88 |
| scBIG-module-ridge | k-shot | 10 | 0.062 [unavailable] | Holm p = 1 | 632.45 | 25.75 |
| GeneCompass-ridge | k-shot | 11 | 0.067 [unavailable] | Holm p = 1 | 692.88 | 40.02 |
| scGPT-pancancer-ridge | k-shot | 12 | 0.083 [unavailable] | Holm p = 1 | 691.89 | 42.50 |
| scGPT-human-ridge | k-shot | 13 | 0.091 [unavailable] | Holm p = 1 | 691.59 | 42.08 |
| scPRINT-ridge | k-shot | 14 | 0.102 [unavailable] | Holm p = 1 | 691.91 | 33.52 |
| Geneformer-104M-ridge | k-shot | 14 | 0.102 [unavailable] | Holm p = 1 | 686.70 | 44.47 |
| ESM2-ridge | k-shot | 14 | 0.102 [unavailable] | Holm p = 1 | 690.54 | 39.58 |
| SCimilarity-ridge | k-shot | 17 | 0.103 [unavailable] | Holm p = 1 | 750.58 | 34.58 |
| NG-MC | k-shot | 18 | 0.148 [unavailable] | Holm p = 1 | 641.63 | 169.44 |
| GenePT-ridge | k-shot | 19 | 0.151 [unavailable] | Holm p = 1 | 714.34 | 39.86 |
| AE-Linear | k-shot | 20 | 0.177 [unavailable] | Holm p = 1 | 791.33 | 67.88 |
| scGPT-PCA-ridge | k-shot | 21 | 0.229 [unavailable] | Holm p = 1 | 666.01 | 42.83 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 0.272 [unavailable] | Holm p = 1 | 803.91 | 37.48 |
| GenePert | k-shot | 23 | 0.472 [unavailable] | Holm p = 1 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 24 | 0.621 [unavailable] | Holm p = 1 | 705.08 | 236.80 |
| NetProp | k-shot | 25 | 0.975 [unavailable] | Holm p = 1 | 567.59 | 73.19 |
| GEARS-fitness | k-shot | 26 | 1.398 [unavailable] | Holm p = 1 | 1211.15 | 255.48 |

#### Development, k = 20, CHyMErA

1 labs, 1 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [unavailable] |  | 567.59 | 73.19 |
| GEARS-fitness | k-shot | 2 | 1.091 [unavailable] | Holm p = 1 | 1211.15 | 255.48 |
| CellGemma-A-token (embedding baseline) | k-shot | 3 | 1.104 [unavailable] | Holm p = 1 | 803.91 | 37.48 |
| MID | k-shot | 4 | 1.118 [unavailable] | Holm p = 1 | 558.13 | 27.03 |
| Opal-v1-API-K562 | k-shot | 4 | 1.118 [unavailable] | Holm p = 1 | 1071.80 | 33.64 |
| Geneformer-v2-ridge | k-shot | 4 | 1.118 [unavailable] | Holm p = 1 | 693.59 | 40.23 |
| MIN | k-shot | 4 | 1.118 [unavailable] | Holm p = 1 | 558.55 | 26.67 |
| ADD | k-shot | 8 | 1.119 [unavailable] | Holm p = 1 | 557.59 | 26.77 |
| Singles-ridge | k-shot | 9 | 1.120 [unavailable] | Holm p = 1 | 559.36 | 25.59 |
| FS_LIN5_lam | k-shot | 9 | 1.120 [unavailable] | Holm p = 1 | 558.29 | 26.88 |
| UCE-33L-ridge | k-shot | 11 | 1.123 [unavailable] | Holm p = 1 | 690.81 | 41.06 |
| GeneCompass-ridge | k-shot | 12 | 1.125 [unavailable] | Holm p = 1 | 692.88 | 40.02 |
| scFoundation-ridge | k-shot | 13 | 1.136 [unavailable] | Holm p = 1 | 692.50 | 34.69 |
| scBIG-module-ridge | k-shot | 14 | 1.141 [unavailable] | Holm p = 1 | 632.45 | 25.75 |
| scGPT-human-ridge | k-shot | 15 | 1.149 [unavailable] | Holm p = 1 | 691.59 | 42.08 |
| SCimilarity-ridge | k-shot | 16 | 1.164 [unavailable] | Holm p = 1 | 750.58 | 34.58 |
| scGPT-PCA-ridge | k-shot | 17 | 1.165 [unavailable] | Holm p = 1 | 666.01 | 42.83 |
| scGPT-pancancer-ridge | k-shot | 18 | 1.166 [unavailable] | Holm p = 1 | 691.89 | 42.50 |
| DeKegel-RF | k-shot | 19 | 1.168 [unavailable] | Holm p = 1 | 705.08 | 236.80 |
| Geneformer-104M-ridge | k-shot | 20 | 1.176 [unavailable] | Holm p = 1 | 686.70 | 44.47 |
| scPRINT-ridge | k-shot | 21 | 1.198 [unavailable] | Holm p = 1 | 691.91 | 33.52 |
| ESM2-ridge | k-shot | 22 | 1.232 [unavailable] | Holm p = 1 | 690.54 | 39.58 |
| AE-Linear | k-shot | 23 | 1.235 [unavailable] | Holm p = 1 | 791.33 | 67.88 |
| GenePT-ridge | k-shot | 24 | 1.263 [unavailable] | Holm p = 1 | 714.34 | 39.86 |
| NG-MC | k-shot | 25 | 1.284 [unavailable] | Holm p = 1 | 641.63 | 169.44 |
| GenePert | k-shot | 26 | 1.440 [unavailable] | Holm p = 1 | 2334.18 | 165.45 |

#### Development, k = 20, CRISPRi

3 labs, 3 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MIN | k-shot | 1 | 0.508 [0.316, 0.758] |  | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 1 | 0.508 [0.322, 0.756] | Holm p = 1 | 558.29 | 26.88 |
| MID | k-shot | 3 | 0.509 [0.307, 0.785] | Holm p = 1 | 558.13 | 27.03 |
| ADD | k-shot | 4 | 0.526 [0.302, 0.881] | Holm p = 1 | 557.59 | 26.77 |
| Singles-ridge | k-shot | 5 | 0.527 [0.308, 0.876] | Holm p = 1 | 559.36 | 25.59 |
| Opal-v1-API-K562 | k-shot | 6 | 0.543 [0.307, 0.829] | Holm p = 1 | 1071.80 | 33.64 |
| NG-MC | k-shot | 7 | 0.570 [0.341, 0.995] | Holm p = 1 | 641.63 | 169.44 |
| AE-Linear | k-shot | 8 | 0.617 [0.398, 1.040] | Holm p = 1 | 791.33 | 67.88 |
| Geneformer-104M-ridge | k-shot | 9 | 0.619 [0.395, 1.080] | Holm p = 1 | 686.70 | 44.47 |
| UCE-33L-ridge | k-shot | 10 | 0.639 [0.436, 1.101] | Holm p = 1 | 690.81 | 41.06 |
| GeneCompass-ridge | k-shot | 11 | 0.681 [0.453, 1.277] | Holm p = 1 | 692.88 | 40.02 |
| SCimilarity-ridge | k-shot | 12 | 0.687 [0.484, 1.195] | Holm p = 1 | 750.58 | 34.58 |
| scFoundation-ridge | k-shot | 12 | 0.687 [0.490, 1.223] | Holm p = 1 | 692.50 | 34.69 |
| scBIG-module-ridge | k-shot | 14 | 0.701 [0.502, 1.196] | Holm p = 1 | 632.45 | 25.75 |
| Geneformer-v2-ridge | k-shot | 15 | 0.704 [0.517, 1.236] | Holm p = 1 | 693.59 | 40.23 |
| scGPT-human-ridge | k-shot | 16 | 0.710 [0.490, 1.323] | Holm p = 1 | 691.59 | 42.08 |
| scGPT-PCA-ridge | k-shot | 17 | 0.739 [0.572, 1.210] | Holm p = 1 | 666.01 | 42.83 |
| scGPT-pancancer-ridge | k-shot | 18 | 0.782 [0.545, 1.491] | Holm p = 1 | 691.89 | 42.50 |
| CellGemma-A-token (embedding baseline) | k-shot | 19 | 0.796 [0.576, 1.491] | Holm p = 1 | 803.91 | 37.48 |
| scPRINT-ridge | k-shot | 20 | 0.836 [0.555, 1.654] | Holm p = 1 | 691.91 | 33.52 |
| GenePT-ridge | k-shot | 21 | 0.907 [0.556, 1.795] | Holm p = 1 | 714.34 | 39.86 |
| ESM2-ridge | k-shot | 22 | 0.923 [0.566, 1.845] | Holm p = 1 | 690.54 | 39.58 |
| GenePert | k-shot | 23 | 0.958 [0.594, 1.944] | Holm p = 1 | 2334.18 | 165.45 |
| NetProp | k-shot | 24 | 0.998 [0.996, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| DeKegel-RF | k-shot | 25 | 1.430 [0.624, 5.029] | Holm p = 1 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.602 [0.932, 3.551] | Holm p = 1 | 1211.15 | 255.48 |

#### Development, k = 20, Cas12a

2 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MIN | k-shot | 1 | 0.871 [0.808, 0.939] |  | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 2 | 0.876 [0.821, 0.934] | Holm p = 1 | 558.29 | 26.88 |
| MID | k-shot | 2 | 0.876 [0.820, 0.936] | Holm p = 1 | 558.13 | 27.03 |
| Opal-v1-API-K562 | k-shot | 4 | 0.884 [0.835, 0.936] | Holm p = 1 | 1071.80 | 33.64 |
| ADD | k-shot | 5 | 0.885 [0.837, 0.935] | Holm p = 1 | 557.59 | 26.77 |
| Singles-ridge | k-shot | 6 | 0.887 [0.842, 0.934] | Holm p = 1 | 559.36 | 25.59 |
| UCE-33L-ridge | k-shot | 7 | 0.891 [0.849, 0.936] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 7 | 0.891 [0.851, 0.934] | Holm p = 1 | 692.50 | 34.69 |
| Geneformer-v2-ridge | k-shot | 9 | 0.902 [0.870, 0.934] | Holm p = 1 | 693.59 | 40.23 |
| GeneCompass-ridge | k-shot | 10 | 0.903 [0.869, 0.938] | Holm p = 1 | 692.88 | 40.02 |
| Geneformer-104M-ridge | k-shot | 11 | 0.908 [0.879, 0.938] | Holm p = 1 | 686.70 | 44.47 |
| CellGemma-A-token (embedding baseline) | k-shot | 12 | 0.923 [0.919, 0.927] | Holm p = 1 | 803.91 | 37.48 |
| scGPT-human-ridge | k-shot | 13 | 0.929 [0.888, 0.972] | Holm p = 1 | 691.59 | 42.08 |
| SCimilarity-ridge | k-shot | 14 | 0.942 [0.933, 0.952] | Holm p = 1 | 750.58 | 34.58 |
| scGPT-pancancer-ridge | k-shot | 15 | 0.943 [0.919, 0.967] | Holm p = 1 | 691.89 | 42.50 |
| scBIG-module-ridge | k-shot | 16 | 0.947 [0.917, 0.978] | Holm p = 1 | 632.45 | 25.75 |
| NG-MC | k-shot | 17 | 0.966 [0.943, 0.990] | Holm p = 1 | 641.63 | 169.44 |
| scGPT-PCA-ridge | k-shot | 18 | 0.982 [0.959, 1.005] | Holm p = 1 | 666.01 | 42.83 |
| scPRINT-ridge | k-shot | 19 | 0.983 [0.971, 0.995] | Holm p = 1 | 691.91 | 33.52 |
| AE-Linear | k-shot | 20 | 0.996 [0.989, 1.004] | Holm p = 1 | 791.33 | 67.88 |
| NetProp | k-shot | 21 | 1.000 [0.999, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| GEARS-fitness | k-shot | 22 | 1.021 [0.720, 1.446] | Holm p = 1 | 1211.15 | 255.48 |
| ESM2-ridge | k-shot | 23 | 1.093 [1.085, 1.100] | Holm p = 1 | 690.54 | 39.58 |
| GenePT-ridge | k-shot | 24 | 1.105 [1.095, 1.115] | Holm p = 1 | 714.34 | 39.86 |
| GenePert | k-shot | 25 | 1.247 [1.180, 1.319] | Holm p = 1 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 26 | 1.749 [0.888, 3.446] | Holm p = 1 | 705.08 | 236.80 |

#### Development, k = 20, Cas9

10 labs, 10 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MID | k-shot | 1 | 0.613 [0.467, 0.761] |  | 558.13 | 27.03 |
| ADD | k-shot | 2 | 0.616 [0.468, 0.764] | Holm p = 1 | 557.59 | 26.77 |
| MIN | k-shot | 3 | 0.619 [0.468, 0.771] | Holm p = 1 | 558.55 | 26.67 |
| Singles-ridge | k-shot | 4 | 0.621 [0.470, 0.772] | Holm p = 1 | 559.36 | 25.59 |
| FS_LIN5_lam | k-shot | 5 | 0.628 [0.474, 0.784] | Holm p = 1 | 558.29 | 26.88 |
| Opal-v1-API-K562 | k-shot | 6 | 0.634 [0.474, 0.790] | Holm p = 1 | 1071.80 | 33.64 |
| UCE-33L-ridge | k-shot | 6 | 0.634 [0.475, 0.795] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 8 | 0.648 [0.485, 0.817] | Holm p = 1 | 692.50 | 34.69 |
| scBIG-module-ridge | k-shot | 9 | 0.664 [0.493, 0.842] | Holm p = 1 | 632.45 | 25.75 |
| GeneCompass-ridge | k-shot | 10 | 0.679 [0.500, 0.878] | Holm p = 0.634766 | 692.88 | 40.02 |
| Geneformer-v2-ridge | k-shot | 11 | 0.682 [0.500, 0.893] | Holm p = 1 | 693.59 | 40.23 |
| scGPT-pancancer-ridge | k-shot | 12 | 0.702 [0.509, 0.951] | Holm p = 1 | 691.89 | 42.50 |
| scGPT-human-ridge | k-shot | 13 | 0.711 [0.507, 0.966] | Holm p = 1 | 691.59 | 42.08 |
| NG-MC | k-shot | 14 | 0.749 [0.520, 1.084] | Holm p = 1 | 641.63 | 169.44 |
| Geneformer-104M-ridge | k-shot | 15 | 0.757 [0.538, 1.021] | Holm p = 1 | 686.70 | 44.47 |
| ESM2-ridge | k-shot | 16 | 0.766 [0.541, 1.060] | Holm p = 0.634766 | 690.54 | 39.58 |
| scPRINT-ridge | k-shot | 17 | 0.767 [0.537, 1.077] | Holm p = 1 | 691.91 | 33.52 |
| AE-Linear | k-shot | 18 | 0.790 [0.579, 1.063] | Holm p = 0.634766 | 791.33 | 67.88 |
| scGPT-PCA-ridge | k-shot | 19 | 0.798 [0.561, 1.119] | Holm p = 1 | 666.01 | 42.83 |
| SCimilarity-ridge | k-shot | 20 | 0.799 [0.562, 1.121] | Holm p = 1 | 750.58 | 34.58 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.801 [0.547, 1.191] | Holm p = 0.634766 | 803.91 | 37.48 |
| GenePT-ridge | k-shot | 22 | 0.813 [0.555, 1.169] | Holm p = 1 | 714.34 | 39.86 |
| NetProp | k-shot | 23 | 0.997 [0.993, 0.999] | Holm p = 0.634766 | 567.59 | 73.19 |
| GenePert | k-shot | 24 | 1.036 [0.673, 1.640] | Holm p = 0.634766 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 1.041 [0.653, 1.747] | Holm p = 0.634766 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.212 [0.712, 2.253] | Holm p = 1 | 1211.15 | 255.48 |

#### Development, k = 20, paired Cas9

1 labs, 1 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.025 [unavailable] |  | 557.59 | 26.77 |
| MID | k-shot | 2 | 0.026 [unavailable] | Holm p = 1 | 558.13 | 27.03 |
| Opal-v1-API-K562 | k-shot | 2 | 0.026 [unavailable] | Holm p = 1 | 1071.80 | 33.64 |
| Singles-ridge | k-shot | 4 | 0.027 [unavailable] | Holm p = 1 | 559.36 | 25.59 |
| MIN | k-shot | 5 | 0.029 [unavailable] | Holm p = 1 | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 6 | 0.031 [unavailable] | Holm p = 1 | 558.29 | 26.88 |
| UCE-33L-ridge | k-shot | 7 | 0.034 [unavailable] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 7 | 0.034 [unavailable] | Holm p = 1 | 692.50 | 34.69 |
| Geneformer-v2-ridge | k-shot | 9 | 0.044 [unavailable] | Holm p = 1 | 693.59 | 40.23 |
| scBIG-module-ridge | k-shot | 10 | 0.053 [unavailable] | Holm p = 1 | 632.45 | 25.75 |
| GeneCompass-ridge | k-shot | 11 | 0.059 [unavailable] | Holm p = 1 | 692.88 | 40.02 |
| scGPT-pancancer-ridge | k-shot | 12 | 0.066 [unavailable] | Holm p = 1 | 691.89 | 42.50 |
| scGPT-human-ridge | k-shot | 13 | 0.078 [unavailable] | Holm p = 1 | 691.59 | 42.08 |
| scPRINT-ridge | k-shot | 14 | 0.085 [unavailable] | Holm p = 1 | 691.91 | 33.52 |
| ESM2-ridge | k-shot | 15 | 0.088 [unavailable] | Holm p = 1 | 690.54 | 39.58 |
| Geneformer-104M-ridge | k-shot | 16 | 0.090 [unavailable] | Holm p = 1 | 686.70 | 44.47 |
| SCimilarity-ridge | k-shot | 17 | 0.091 [unavailable] | Holm p = 1 | 750.58 | 34.58 |
| GenePT-ridge | k-shot | 18 | 0.127 [unavailable] | Holm p = 1 | 714.34 | 39.86 |
| NG-MC | k-shot | 19 | 0.135 [unavailable] | Holm p = 1 | 641.63 | 169.44 |
| AE-Linear | k-shot | 20 | 0.166 [unavailable] | Holm p = 1 | 791.33 | 67.88 |
| scGPT-PCA-ridge | k-shot | 21 | 0.199 [unavailable] | Holm p = 1 | 666.01 | 42.83 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 0.233 [unavailable] | Holm p = 1 | 803.91 | 37.48 |
| GenePert | k-shot | 23 | 0.421 [unavailable] | Holm p = 1 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 24 | 0.592 [unavailable] | Holm p = 1 | 705.08 | 236.80 |
| NetProp | k-shot | 25 | 0.951 [unavailable] | Holm p = 1 | 567.59 | 73.19 |
| GEARS-fitness | k-shot | 26 | 1.339 [unavailable] | Holm p = 1 | 1211.15 | 255.48 |

#### Development, k = 50, CHyMErA

1 labs, 1 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| GEARS-fitness | k-shot | 1 | 0.917 [unavailable] |  | 1211.15 | 255.48 |
| CellGemma-A-token (embedding baseline) | k-shot | 2 | 0.944 [unavailable] | Holm p = 1 | 803.91 | 37.48 |
| FS_LIN5_lam | k-shot | 3 | 0.960 [unavailable] | Holm p = 1 | 558.29 | 26.88 |
| GeneCompass-ridge | k-shot | 3 | 0.960 [unavailable] | Holm p = 1 | 692.88 | 40.02 |
| Singles-ridge | k-shot | 3 | 0.960 [unavailable] | Holm p = 1 | 559.36 | 25.59 |
| MID | k-shot | 6 | 0.961 [unavailable] | Holm p = 1 | 558.13 | 27.03 |
| Opal-v1-API-K562 | k-shot | 6 | 0.961 [unavailable] | Holm p = 1 | 1071.80 | 33.64 |
| MIN | k-shot | 6 | 0.961 [unavailable] | Holm p = 1 | 558.55 | 26.67 |
| ADD | k-shot | 6 | 0.961 [unavailable] | Holm p = 1 | 557.59 | 26.77 |
| UCE-33L-ridge | k-shot | 6 | 0.961 [unavailable] | Holm p = 1 | 690.81 | 41.06 |
| Geneformer-v2-ridge | k-shot | 11 | 0.963 [unavailable] | Holm p = 1 | 693.59 | 40.23 |
| scFoundation-ridge | k-shot | 12 | 0.971 [unavailable] | Holm p = 1 | 692.50 | 34.69 |
| scGPT-human-ridge | k-shot | 13 | 0.980 [unavailable] | Holm p = 1 | 691.59 | 42.08 |
| scBIG-module-ridge | k-shot | 14 | 0.992 [unavailable] | Holm p = 1 | 632.45 | 25.75 |
| NetProp | k-shot | 15 | 0.999 [unavailable] | Holm p = 1 | 567.59 | 73.19 |
| scGPT-pancancer-ridge | k-shot | 16 | 1.003 [unavailable] | Holm p = 1 | 691.89 | 42.50 |
| DeKegel-RF | k-shot | 17 | 1.004 [unavailable] | Holm p = 1 | 705.08 | 236.80 |
| SCimilarity-ridge | k-shot | 18 | 1.005 [unavailable] | Holm p = 1 | 750.58 | 34.58 |
| scGPT-PCA-ridge | k-shot | 19 | 1.010 [unavailable] | Holm p = 1 | 666.01 | 42.83 |
| Geneformer-104M-ridge | k-shot | 20 | 1.014 [unavailable] | Holm p = 1 | 686.70 | 44.47 |
| scPRINT-ridge | k-shot | 21 | 1.030 [unavailable] | Holm p = 1 | 691.91 | 33.52 |
| AE-Linear | k-shot | 22 | 1.063 [unavailable] | Holm p = 1 | 791.33 | 67.88 |
| ESM2-ridge | k-shot | 23 | 1.075 [unavailable] | Holm p = 1 | 690.54 | 39.58 |
| GenePT-ridge | k-shot | 24 | 1.101 [unavailable] | Holm p = 1 | 714.34 | 39.86 |
| NG-MC | k-shot | 25 | 1.102 [unavailable] | Holm p = 1 | 641.63 | 169.44 |
| GenePert | k-shot | 26 | 1.246 [unavailable] | Holm p = 1 | 2334.18 | 165.45 |

#### Development, k = 50, CRISPRi

3 labs, 3 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.438 [0.282, 0.617] |  | 557.59 | 26.77 |
| Singles-ridge | k-shot | 2 | 0.439 [0.284, 0.618] | Holm p = 1 | 559.36 | 25.59 |
| MID | k-shot | 3 | 0.443 [0.285, 0.630] | Holm p = 1 | 558.13 | 27.03 |
| MIN | k-shot | 4 | 0.449 [0.289, 0.647] | Holm p = 1 | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 5 | 0.450 [0.292, 0.647] | Holm p = 1 | 558.29 | 26.88 |
| Opal-v1-API-K562 | k-shot | 6 | 0.474 [0.285, 0.703] | Holm p = 1 | 1071.80 | 33.64 |
| NG-MC | k-shot | 7 | 0.492 [0.323, 0.757] | Holm p = 1 | 641.63 | 169.44 |
| AE-Linear | k-shot | 8 | 0.518 [0.369, 0.749] | Holm p = 1 | 791.33 | 67.88 |
| Geneformer-104M-ridge | k-shot | 9 | 0.544 [0.379, 0.852] | Holm p = 1 | 686.70 | 44.47 |
| UCE-33L-ridge | k-shot | 10 | 0.546 [0.403, 0.832] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 11 | 0.576 [0.439, 0.894] | Holm p = 1 | 692.50 | 34.69 |
| GeneCompass-ridge | k-shot | 12 | 0.579 [0.428, 0.934] | Holm p = 1 | 692.88 | 40.02 |
| SCimilarity-ridge | k-shot | 13 | 0.583 [0.450, 0.898] | Holm p = 1 | 750.58 | 34.58 |
| scBIG-module-ridge | k-shot | 14 | 0.601 [0.448, 0.978] | Holm p = 1 | 632.45 | 25.75 |
| Geneformer-v2-ridge | k-shot | 15 | 0.602 [0.463, 0.966] | Holm p = 1 | 693.59 | 40.23 |
| scGPT-human-ridge | k-shot | 16 | 0.610 [0.452, 1.029] | Holm p = 1 | 691.59 | 42.08 |
| scGPT-PCA-ridge | k-shot | 17 | 0.647 [0.504, 0.970] | Holm p = 1 | 666.01 | 42.83 |
| scGPT-pancancer-ridge | k-shot | 18 | 0.691 [0.488, 1.203] | Holm p = 1 | 691.89 | 42.50 |
| CellGemma-A-token (embedding baseline) | k-shot | 19 | 0.704 [0.521, 1.260] | Holm p = 1 | 803.91 | 37.48 |
| scPRINT-ridge | k-shot | 20 | 0.712 [0.491, 1.241] | Holm p = 1 | 691.91 | 33.52 |
| GenePT-ridge | k-shot | 21 | 0.780 [0.501, 1.441] | Holm p = 1 | 714.34 | 39.86 |
| ESM2-ridge | k-shot | 22 | 0.781 [0.506, 1.359] | Holm p = 1 | 690.54 | 39.58 |
| GenePert | k-shot | 23 | 0.858 [0.530, 1.635] | Holm p = 1 | 2334.18 | 165.45 |
| NetProp | k-shot | 24 | 0.997 [0.990, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| DeKegel-RF | k-shot | 25 | 1.283 [0.595, 4.475] | Holm p = 1 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.423 [0.799, 3.228] | Holm p = 1 | 1211.15 | 255.48 |

#### Development, k = 50, Cas12a

2 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MIN | k-shot | 1 | 0.769 [0.646, 0.915] |  | 558.55 | 26.67 |
| MID | k-shot | 2 | 0.770 [0.647, 0.916] | Holm p = 1 | 558.13 | 27.03 |
| ADD | k-shot | 3 | 0.771 [0.648, 0.917] | Holm p = 1 | 557.59 | 26.77 |
| FS_LIN5_lam | k-shot | 3 | 0.771 [0.649, 0.916] | Holm p = 1 | 558.29 | 26.88 |
| Singles-ridge | k-shot | 5 | 0.772 [0.650, 0.917] | Holm p = 1 | 559.36 | 25.59 |
| Opal-v1-API-K562 | k-shot | 6 | 0.778 [0.661, 0.916] | Holm p = 1 | 1071.80 | 33.64 |
| UCE-33L-ridge | k-shot | 7 | 0.780 [0.663, 0.918] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 8 | 0.784 [0.671, 0.916] | Holm p = 1 | 692.50 | 34.69 |
| GeneCompass-ridge | k-shot | 9 | 0.785 [0.674, 0.915] | Holm p = 1 | 692.88 | 40.02 |
| Geneformer-v2-ridge | k-shot | 10 | 0.786 [0.679, 0.909] | Holm p = 1 | 693.59 | 40.23 |
| Geneformer-104M-ridge | k-shot | 11 | 0.802 [0.706, 0.910] | Holm p = 1 | 686.70 | 44.47 |
| CellGemma-A-token (embedding baseline) | k-shot | 12 | 0.808 [0.726, 0.900] | Holm p = 1 | 803.91 | 37.48 |
| scGPT-human-ridge | k-shot | 13 | 0.819 [0.706, 0.951] | Holm p = 1 | 691.59 | 42.08 |
| SCimilarity-ridge | k-shot | 14 | 0.821 [0.719, 0.937] | Holm p = 1 | 750.58 | 34.58 |
| scGPT-pancancer-ridge | k-shot | 15 | 0.823 [0.716, 0.947] | Holm p = 1 | 691.89 | 42.50 |
| scBIG-module-ridge | k-shot | 16 | 0.825 [0.718, 0.947] | Holm p = 1 | 632.45 | 25.75 |
| scGPT-PCA-ridge | k-shot | 17 | 0.839 [0.752, 0.937] | Holm p = 1 | 666.01 | 42.83 |
| NG-MC | k-shot | 18 | 0.857 [0.745, 0.986] | Holm p = 1 | 641.63 | 169.44 |
| scPRINT-ridge | k-shot | 19 | 0.861 [0.765, 0.969] | Holm p = 1 | 691.91 | 33.52 |
| AE-Linear | k-shot | 20 | 0.899 [0.822, 0.984] | Holm p = 1 | 791.33 | 67.88 |
| GEARS-fitness | k-shot | 21 | 0.919 [0.726, 1.164] | Holm p = 1 | 1211.15 | 255.48 |
| ESM2-ridge | k-shot | 22 | 0.936 [0.823, 1.065] | Holm p = 1 | 690.54 | 39.58 |
| GenePT-ridge | k-shot | 23 | 0.980 [0.880, 1.090] | Holm p = 1 | 714.34 | 39.86 |
| NetProp | k-shot | 24 | 0.999 [0.999, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| GenePert | k-shot | 25 | 1.166 [1.145, 1.189] | Holm p = 1 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 26 | 1.637 [0.885, 3.031] | Holm p = 1 | 705.08 | 236.80 |

#### Development, k = 50, Cas9

10 labs, 10 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.525 [0.388, 0.670] |  | 557.59 | 26.77 |
| Singles-ridge | k-shot | 2 | 0.526 [0.388, 0.671] | Holm p = 1 | 559.36 | 25.59 |
| MID | k-shot | 2 | 0.526 [0.388, 0.672] | Holm p = 1 | 558.13 | 27.03 |
| MIN | k-shot | 4 | 0.528 [0.389, 0.676] | Holm p = 1 | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 4 | 0.528 [0.389, 0.677] | Holm p = 1 | 558.29 | 26.88 |
| UCE-33L-ridge | k-shot | 6 | 0.533 [0.391, 0.686] | Holm p = 1 | 690.81 | 41.06 |
| Opal-v1-API-K562 | k-shot | 7 | 0.549 [0.400, 0.707] | Holm p = 1 | 1071.80 | 33.64 |
| scFoundation-ridge | k-shot | 7 | 0.549 [0.404, 0.706] | Holm p = 1 | 692.50 | 34.69 |
| scBIG-module-ridge | k-shot | 9 | 0.566 [0.413, 0.737] | Holm p = 1 | 632.45 | 25.75 |
| GeneCompass-ridge | k-shot | 10 | 0.573 [0.411, 0.761] | Holm p = 0.964844 | 692.88 | 40.02 |
| Geneformer-v2-ridge | k-shot | 11 | 0.579 [0.418, 0.779] | Holm p = 1 | 693.59 | 40.23 |
| scGPT-pancancer-ridge | k-shot | 12 | 0.597 [0.422, 0.817] | Holm p = 1 | 691.89 | 42.50 |
| scGPT-human-ridge | k-shot | 13 | 0.601 [0.422, 0.836] | Holm p = 1 | 691.59 | 42.08 |
| ESM2-ridge | k-shot | 14 | 0.640 [0.444, 0.905] | Holm p = 0.634766 | 690.54 | 39.58 |
| NG-MC | k-shot | 15 | 0.647 [0.433, 0.966] | Holm p = 0.634766 | 641.63 | 169.44 |
| Geneformer-104M-ridge | k-shot | 16 | 0.653 [0.455, 0.907] | Holm p = 0.964844 | 686.70 | 44.47 |
| scPRINT-ridge | k-shot | 17 | 0.655 [0.445, 0.947] | Holm p = 0.634766 | 691.91 | 33.52 |
| AE-Linear | k-shot | 18 | 0.677 [0.477, 0.943] | Holm p = 0.634766 | 791.33 | 67.88 |
| GenePT-ridge | k-shot | 19 | 0.681 [0.457, 0.988] | Holm p = 1 | 714.34 | 39.86 |
| SCimilarity-ridge | k-shot | 20 | 0.682 [0.464, 0.989] | Holm p = 0.964844 | 750.58 | 34.58 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.683 [0.459, 1.042] | Holm p = 0.634766 | 803.91 | 37.48 |
| scGPT-PCA-ridge | k-shot | 22 | 0.684 [0.470, 0.984] | Holm p = 0.964844 | 666.01 | 42.83 |
| GenePert | k-shot | 23 | 0.894 [0.556, 1.457] | Holm p = 0.634766 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 24 | 0.901 [0.540, 1.524] | Holm p = 0.964844 | 705.08 | 236.80 |
| NetProp | k-shot | 25 | 0.993 [0.985, 0.998] | Holm p = 0.634766 | 567.59 | 73.19 |
| GEARS-fitness | k-shot | 26 | 1.049 [0.606, 1.978] | Holm p = 0.634766 | 1211.15 | 255.48 |

#### Development, k = 50, paired Cas9

1 labs, 1 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.021 [unavailable] |  | 557.59 | 26.77 |
| Singles-ridge | k-shot | 1 | 0.021 [unavailable] | Holm p = 1 | 559.36 | 25.59 |
| MID | k-shot | 1 | 0.021 [unavailable] | Holm p = 1 | 558.13 | 27.03 |
| Opal-v1-API-K562 | k-shot | 1 | 0.021 [unavailable] | Holm p = 1 | 1071.80 | 33.64 |
| MIN | k-shot | 5 | 0.022 [unavailable] | Holm p = 1 | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 6 | 0.023 [unavailable] | Holm p = 1 | 558.29 | 26.88 |
| UCE-33L-ridge | k-shot | 7 | 0.027 [unavailable] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 8 | 0.028 [unavailable] | Holm p = 1 | 692.50 | 34.69 |
| Geneformer-v2-ridge | k-shot | 9 | 0.039 [unavailable] | Holm p = 1 | 693.59 | 40.23 |
| scBIG-module-ridge | k-shot | 10 | 0.046 [unavailable] | Holm p = 1 | 632.45 | 25.75 |
| GeneCompass-ridge | k-shot | 11 | 0.052 [unavailable] | Holm p = 1 | 692.88 | 40.02 |
| scGPT-pancancer-ridge | k-shot | 12 | 0.059 [unavailable] | Holm p = 1 | 691.89 | 42.50 |
| scGPT-human-ridge | k-shot | 13 | 0.064 [unavailable] | Holm p = 1 | 691.59 | 42.08 |
| ESM2-ridge | k-shot | 14 | 0.077 [unavailable] | Holm p = 1 | 690.54 | 39.58 |
| scPRINT-ridge | k-shot | 15 | 0.078 [unavailable] | Holm p = 1 | 691.91 | 33.52 |
| Geneformer-104M-ridge | k-shot | 16 | 0.081 [unavailable] | Holm p = 1 | 686.70 | 44.47 |
| SCimilarity-ridge | k-shot | 17 | 0.084 [unavailable] | Holm p = 1 | 750.58 | 34.58 |
| GenePT-ridge | k-shot | 18 | 0.109 [unavailable] | Holm p = 1 | 714.34 | 39.86 |
| NG-MC | k-shot | 19 | 0.118 [unavailable] | Holm p = 1 | 641.63 | 169.44 |
| AE-Linear | k-shot | 20 | 0.145 [unavailable] | Holm p = 1 | 791.33 | 67.88 |
| scGPT-PCA-ridge | k-shot | 21 | 0.175 [unavailable] | Holm p = 1 | 666.01 | 42.83 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 0.200 [unavailable] | Holm p = 1 | 803.91 | 37.48 |
| GenePert | k-shot | 23 | 0.391 [unavailable] | Holm p = 1 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 24 | 0.528 [unavailable] | Holm p = 1 | 705.08 | 236.80 |
| NetProp | k-shot | 25 | 0.889 [unavailable] | Holm p = 1 | 567.59 | 73.19 |
| GEARS-fitness | k-shot | 26 | 1.226 [unavailable] | Holm p = 1 | 1211.15 | 255.48 |

#### Retrospective SHEN26, k = 0, Cas9

1 labs, 2 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MID | 1 | 1.000 [1.000, 1.000] |  | 260.62 | 1.33 |
| NetProp | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 271.36 | 10.72 |
| Opal-v1-API-K562 | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 719.59 | 2.55 |
| scPRINT-ridge | 4 | 1.017 [0.990, 1.045] | Holm p = 1 | 414.61 | 2.23 |
| scGPT-pancancer-ridge | 5 | 1.029 [0.997, 1.062] | Holm p = 1 | 413.54 | 2.47 |
| ESM2-ridge | 6 | 1.033 [0.995, 1.072] | Holm p = 1 | 410.77 | 1.91 |
| Geneformer-v2-ridge | 7 | 1.035 [0.998, 1.074] | Holm p = 1 | 415.00 | 2.58 |
| CellGemma-A-token (embedding baseline) | 8 | 1.040 [1.028, 1.052] | Holm p = 1 | 560.18 | 3.34 |
| GeneCompass-ridge | 9 | 1.043 [1.013, 1.074] | Holm p = 1 | 413.49 | 2.48 |
| scGPT-human-ridge | 10 | 1.051 [1.029, 1.074] | Holm p = 1 | 414.30 | 2.41 |
| UCE-33L-ridge | 11 | 1.052 [1.012, 1.093] | Holm p = 1 | 415.40 | 2.58 |
| Singles-ridge | 11 | 1.052 [1.043, 1.062] | Holm p = 1 | 295.15 | 1.42 |
| scFoundation-ridge | 13 | 1.059 [1.024, 1.096] | Holm p = 1 | 415.68 | 2.34 |
| scBIG-module-ridge | 14 | 1.069 [1.051, 1.088] | Holm p = 1 | 369.09 | 2.70 |
| ADD | 15 | 1.104 [1.041, 1.169] | Holm p = 1 | 258.21 | 1.38 |
| NG-MC | 16 | 1.124 [1.059, 1.193] | Holm p = 1 | 412.61 | 6.92 |
| GEARS-fitness | 17 | 1.130 [1.116, 1.144] | Holm p = 1 | 835.38 | 18.81 |
| GenePT-ridge | 18 | 1.138 [1.123, 1.154] | Holm p = 1 | 425.59 | 1.92 |
| Geneformer-104M-ridge | 19 | 1.158 [1.065, 1.260] | Holm p = 1 | 436.43 | 2.72 |
| SCimilarity-ridge | 20 | 1.193 [1.118, 1.274] | Holm p = 1 | 505.31 | 2.41 |
| AE-Linear | 21 | 1.214 [1.125, 1.310] | Holm p = 1 | 542.74 | 3.41 |
| scGPT-PCA-ridge | 22 | 1.216 [1.110, 1.333] | Holm p = 1 | 398.89 | 2.55 |
| MIN | 23 | 1.296 [1.250, 1.344] | Holm p = 1 | 258.65 | 1.39 |
| DeKegel-RF | 24 | 1.410 [1.283, 1.549] | Holm p = 1 | 402.19 | 8.39 |
| GenePert | 25 | 1.579 [1.426, 1.748] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 5, Cas9

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 271.36 | 10.72 |
| MID | k-shot | 2 | 1.219 [1.125, 1.321] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 2 | 1.219 [1.125, 1.321] | Holm p = 1 | 719.59 | 2.55 |
| MIN | k-shot | 4 | 1.236 [1.136, 1.344] | Holm p = 1 | 258.65 | 1.39 |
| ADD | k-shot | 5 | 1.244 [1.149, 1.347] | Holm p = 1 | 258.21 | 1.38 |
| Singles-ridge | k-shot | 6 | 1.251 [1.138, 1.375] | Holm p = 1 | 295.15 | 1.42 |
| scBIG-module-ridge | k-shot | 7 | 1.256 [1.164, 1.356] | Holm p = 1 | 369.09 | 2.70 |
| UCE-33L-ridge | k-shot | 8 | 1.267 [1.141, 1.407] | Holm p = 1 | 415.40 | 2.58 |
| Geneformer-v2-ridge | k-shot | 8 | 1.267 [1.145, 1.403] | Holm p = 1 | 415.00 | 2.58 |
| NG-MC | k-shot | 10 | 1.270 [1.173, 1.375] | Holm p = 1 | 412.61 | 6.92 |
| scFoundation-ridge | k-shot | 11 | 1.271 [1.156, 1.397] | Holm p = 1 | 415.68 | 2.34 |
| FS_LIN5_lam | k-shot | 12 | 1.281 [1.137, 1.444] | Holm p = 1 | 258.07 | 1.31 |
| Geneformer-104M-ridge | k-shot | 13 | 1.284 [1.198, 1.376] | Holm p = 1 | 436.43 | 2.72 |
| GeneCompass-ridge | k-shot | 14 | 1.285 [1.180, 1.399] | Holm p = 1 | 413.49 | 2.48 |
| scGPT-pancancer-ridge | k-shot | 15 | 1.292 [1.172, 1.423] | Holm p = 1 | 413.54 | 2.47 |
| CellGemma-A-token (embedding baseline) | k-shot | 16 | 1.296 [1.236, 1.358] | Holm p = 1 | 560.18 | 3.34 |
| scGPT-human-ridge | k-shot | 17 | 1.309 [1.197, 1.431] | Holm p = 1 | 414.30 | 2.41 |
| DeKegel-RF | k-shot | 18 | 1.321 [1.252, 1.393] | Holm p = 1 | 402.19 | 8.39 |
| scGPT-PCA-ridge | k-shot | 19 | 1.328 [1.260, 1.400] | Holm p = 1 | 398.89 | 2.55 |
| scPRINT-ridge | k-shot | 20 | 1.329 [1.205, 1.466] | Holm p = 1 | 414.61 | 2.23 |
| SCimilarity-ridge | k-shot | 21 | 1.330 [1.243, 1.423] | Holm p = 1 | 505.31 | 2.41 |
| ESM2-ridge | k-shot | 22 | 1.374 [1.241, 1.521] | Holm p = 1 | 410.77 | 1.91 |
| AE-Linear | k-shot | 23 | 1.385 [1.292, 1.485] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 24 | 1.484 [1.365, 1.614] | Holm p = 1 | 425.59 | 1.92 |
| GEARS-fitness | k-shot | 25 | 1.588 [1.533, 1.646] | Holm p = 1 | 835.38 | 18.81 |
| GenePert | k-shot | 26 | 1.688 [1.564, 1.822] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 10, Cas9

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 271.36 | 10.72 |
| MID | k-shot | 2 | 1.167 [1.110, 1.226] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 2 | 1.167 [1.110, 1.226] | Holm p = 1 | 719.59 | 2.55 |
| MIN | k-shot | 2 | 1.167 [1.107, 1.230] | Holm p = 1 | 258.65 | 1.39 |
| ADD | k-shot | 5 | 1.177 [1.122, 1.235] | Holm p = 1 | 258.21 | 1.38 |
| FS_LIN5_lam | k-shot | 6 | 1.190 [1.127, 1.257] | Holm p = 1 | 258.07 | 1.31 |
| Singles-ridge | k-shot | 7 | 1.191 [1.132, 1.252] | Holm p = 1 | 295.15 | 1.42 |
| UCE-33L-ridge | k-shot | 8 | 1.198 [1.134, 1.265] | Holm p = 1 | 415.40 | 2.58 |
| Geneformer-v2-ridge | k-shot | 8 | 1.198 [1.138, 1.261] | Holm p = 1 | 415.00 | 2.58 |
| NG-MC | k-shot | 10 | 1.203 [1.150, 1.259] | Holm p = 1 | 412.61 | 6.92 |
| CellGemma-A-token (embedding baseline) | k-shot | 11 | 1.205 [1.189, 1.221] | Holm p = 1 | 560.18 | 3.34 |
| Geneformer-104M-ridge | k-shot | 12 | 1.207 [1.168, 1.246] | Holm p = 1 | 436.43 | 2.72 |
| scBIG-module-ridge | k-shot | 12 | 1.207 [1.155, 1.262] | Holm p = 1 | 369.09 | 2.70 |
| GeneCompass-ridge | k-shot | 14 | 1.212 [1.161, 1.265] | Holm p = 1 | 413.49 | 2.48 |
| scFoundation-ridge | k-shot | 14 | 1.212 [1.148, 1.278] | Holm p = 1 | 415.68 | 2.34 |
| scGPT-pancancer-ridge | k-shot | 16 | 1.217 [1.162, 1.276] | Holm p = 1 | 413.54 | 2.47 |
| scGPT-human-ridge | k-shot | 17 | 1.234 [1.190, 1.278] | Holm p = 1 | 414.30 | 2.41 |
| scGPT-PCA-ridge | k-shot | 18 | 1.239 [1.186, 1.293] | Holm p = 1 | 398.89 | 2.55 |
| DeKegel-RF | k-shot | 19 | 1.241 [1.197, 1.288] | Holm p = 1 | 402.19 | 8.39 |
| SCimilarity-ridge | k-shot | 20 | 1.242 [1.196, 1.290] | Holm p = 1 | 505.31 | 2.41 |
| scPRINT-ridge | k-shot | 21 | 1.247 [1.197, 1.299] | Holm p = 1 | 414.61 | 2.23 |
| ESM2-ridge | k-shot | 22 | 1.280 [1.209, 1.356] | Holm p = 1 | 410.77 | 1.91 |
| AE-Linear | k-shot | 23 | 1.327 [1.280, 1.377] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 24 | 1.426 [1.357, 1.498] | Holm p = 1 | 425.59 | 1.92 |
| GEARS-fitness | k-shot | 25 | 1.471 [1.451, 1.491] | Holm p = 1 | 835.38 | 18.81 |
| GenePert | k-shot | 26 | 1.522 [1.465, 1.581] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 20, Cas9

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 271.36 | 10.72 |
| MIN | k-shot | 2 | 1.101 [1.042, 1.164] | Holm p = 1 | 258.65 | 1.39 |
| MID | k-shot | 3 | 1.102 [1.043, 1.165] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 3 | 1.102 [1.043, 1.165] | Holm p = 1 | 719.59 | 2.55 |
| ADD | k-shot | 5 | 1.106 [1.047, 1.168] | Holm p = 1 | 258.21 | 1.38 |
| FS_LIN5_lam | k-shot | 6 | 1.109 [1.039, 1.184] | Holm p = 1 | 258.07 | 1.31 |
| Singles-ridge | k-shot | 7 | 1.110 [1.045, 1.179] | Holm p = 1 | 295.15 | 1.42 |
| UCE-33L-ridge | k-shot | 8 | 1.117 [1.052, 1.186] | Holm p = 1 | 415.40 | 2.58 |
| Geneformer-v2-ridge | k-shot | 9 | 1.118 [1.054, 1.186] | Holm p = 1 | 415.00 | 2.58 |
| GeneCompass-ridge | k-shot | 10 | 1.126 [1.062, 1.193] | Holm p = 1 | 413.49 | 2.48 |
| scFoundation-ridge | k-shot | 11 | 1.127 [1.062, 1.196] | Holm p = 1 | 415.68 | 2.34 |
| scBIG-module-ridge | k-shot | 12 | 1.130 [1.074, 1.189] | Holm p = 1 | 369.09 | 2.70 |
| CellGemma-A-token (embedding baseline) | k-shot | 13 | 1.131 [1.082, 1.181] | Holm p = 1 | 560.18 | 3.34 |
| NG-MC | k-shot | 14 | 1.140 [1.076, 1.207] | Holm p = 1 | 412.61 | 6.92 |
| Geneformer-104M-ridge | k-shot | 15 | 1.142 [1.095, 1.192] | Holm p = 1 | 436.43 | 2.72 |
| scGPT-pancancer-ridge | k-shot | 16 | 1.145 [1.088, 1.204] | Holm p = 1 | 413.54 | 2.47 |
| scGPT-human-ridge | k-shot | 17 | 1.147 [1.098, 1.198] | Holm p = 1 | 414.30 | 2.41 |
| scPRINT-ridge | k-shot | 18 | 1.163 [1.115, 1.212] | Holm p = 1 | 414.61 | 2.23 |
| SCimilarity-ridge | k-shot | 19 | 1.171 [1.119, 1.225] | Holm p = 1 | 505.31 | 2.41 |
| DeKegel-RF | k-shot | 20 | 1.172 [1.120, 1.227] | Holm p = 1 | 402.19 | 8.39 |
| scGPT-PCA-ridge | k-shot | 21 | 1.180 [1.136, 1.225] | Holm p = 1 | 398.89 | 2.55 |
| ESM2-ridge | k-shot | 22 | 1.201 [1.135, 1.271] | Holm p = 1 | 410.77 | 1.91 |
| AE-Linear | k-shot | 23 | 1.242 [1.207, 1.278] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 24 | 1.307 [1.262, 1.354] | Holm p = 1 | 425.59 | 1.92 |
| GEARS-fitness | k-shot | 25 | 1.343 [1.338, 1.347] | Holm p = 1 | 835.38 | 18.81 |
| GenePert | k-shot | 26 | 1.429 [1.402, 1.457] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 50, Cas9

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MIN | k-shot | 1 | 0.966 [0.934, 0.998] |  | 258.65 | 1.39 |
| FS_LIN5_lam | k-shot | 1 | 0.966 [0.933, 0.999] | Holm p = 1 | 258.07 | 1.31 |
| MID | k-shot | 3 | 0.967 [0.936, 0.998] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 3 | 0.967 [0.936, 0.998] | Holm p = 1 | 719.59 | 2.55 |
| Singles-ridge | k-shot | 5 | 0.968 [0.937, 0.999] | Holm p = 1 | 295.15 | 1.42 |
| ADD | k-shot | 5 | 0.968 [0.938, 0.999] | Holm p = 1 | 258.21 | 1.38 |
| UCE-33L-ridge | k-shot | 7 | 0.973 [0.939, 1.008] | Holm p = 1 | 415.40 | 2.58 |
| Geneformer-v2-ridge | k-shot | 8 | 0.975 [0.939, 1.013] | Holm p = 1 | 415.00 | 2.58 |
| scFoundation-ridge | k-shot | 9 | 0.981 [0.952, 1.012] | Holm p = 1 | 415.68 | 2.34 |
| GeneCompass-ridge | k-shot | 10 | 0.982 [0.952, 1.013] | Holm p = 1 | 413.49 | 2.48 |
| scBIG-module-ridge | k-shot | 11 | 0.986 [0.955, 1.017] | Holm p = 1 | 369.09 | 2.70 |
| NG-MC | k-shot | 12 | 0.993 [0.958, 1.029] | Holm p = 1 | 412.61 | 6.92 |
| Geneformer-104M-ridge | k-shot | 13 | 0.996 [0.975, 1.019] | Holm p = 1 | 436.43 | 2.72 |
| scGPT-pancancer-ridge | k-shot | 14 | 0.997 [0.967, 1.027] | Holm p = 1 | 413.54 | 2.47 |
| NetProp | k-shot | 15 | 0.999 [0.999, 1.000] | Holm p = 1 | 271.36 | 10.72 |
| scGPT-human-ridge | k-shot | 16 | 1.003 [0.979, 1.027] | Holm p = 1 | 414.30 | 2.41 |
| CellGemma-A-token (embedding baseline) | k-shot | 17 | 1.006 [0.976, 1.037] | Holm p = 1 | 560.18 | 3.34 |
| scPRINT-ridge | k-shot | 18 | 1.016 [0.992, 1.041] | Holm p = 1 | 414.61 | 2.23 |
| scGPT-PCA-ridge | k-shot | 19 | 1.032 [1.011, 1.054] | Holm p = 1 | 398.89 | 2.55 |
| SCimilarity-ridge | k-shot | 20 | 1.035 [0.998, 1.073] | Holm p = 1 | 505.31 | 2.41 |
| DeKegel-RF | k-shot | 20 | 1.035 [1.015, 1.055] | Holm p = 1 | 402.19 | 8.39 |
| ESM2-ridge | k-shot | 22 | 1.051 [1.012, 1.092] | Holm p = 1 | 410.77 | 1.91 |
| AE-Linear | k-shot | 23 | 1.090 [1.076, 1.103] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 24 | 1.149 [1.118, 1.181] | Holm p = 1 | 425.59 | 1.92 |
| GEARS-fitness | k-shot | 25 | 1.212 [1.205, 1.218] | Holm p = 1 | 835.38 | 18.81 |
| GenePert | k-shot | 26 | 1.252 [1.252, 1.253] | Holm p = 1 | 795.48 | 233.98 |

#### Locked test, k = 0, Cas9

1 labs, 1 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MIN | 1 | 0.674 [unavailable] |  | 351.06 | 8.22 |
| MID | 2 | 1.000 [unavailable] | Holm p = 1 | 350.75 | 8.98 |
| NetProp | 2 | 1.000 [unavailable] | Holm p = 1 | 364.56 | 104.00 |
| Opal-v1-API-K562 | 4 | 1.004 [unavailable] | Holm p = 1 | 836.21 | 28.92 |
| GEARS-fitness | 5 | 1.005 [unavailable] | Holm p = 1 | 925.56 | 42.97 |
| DeKegel-RF | 6 | 1.367 [unavailable] | Holm p = 1 | 495.46 | 114.06 |
| scBIG-module-ridge | 7 | 1.406 [unavailable] | Holm p = 1 | 461.85 | 13.89 |
| Singles-ridge | 8 | 1.431 [unavailable] | Holm p = 1 | 387.49 | 8.94 |
| GenePert | 9 | 1.452 [unavailable] | Holm p = 1 | 887.64 | 249.22 |
| Geneformer-104M-ridge | 10 | 1.600 [unavailable] | Holm p = 1 | 528.39 | 18.08 |
| AE-Linear | 11 | 1.601 [unavailable] | Holm p = 1 | 635.81 | 19.78 |
| CellGemma-A-token (embedding baseline) | 12 | 1.611 [unavailable] | Holm p = 1 | 652.75 | 13.98 |
| SCimilarity-ridge | 13 | 1.614 [unavailable] | Holm p = 1 | 598.80 | 14.34 |
| scGPT-PCA-ridge | 14 | 1.635 [unavailable] | Holm p = 1 | 491.12 | 18.83 |
| NG-MC | 15 | 1.647 [unavailable] | Holm p = 1 | 487.06 | 22.77 |
| ADD | 16 | 1.651 [unavailable] | Holm p = 1 | 350.35 | 8.28 |
| GenePT-ridge | 17 | 1.739 [unavailable] | Holm p = 1 | 518.05 | 16.77 |
| ESM2-ridge | 18 | 1.814 [unavailable] | Holm p = 1 | 505.91 | 17.05 |
| scGPT-human-ridge | 19 | 1.868 [unavailable] | Holm p = 1 | 510.16 | 17.02 |
| scGPT-pancancer-ridge | 20 | 1.871 [unavailable] | Holm p = 1 | 508.79 | 17.48 |
| scPRINT-ridge | 21 | 1.887 [unavailable] | Holm p = 1 | 510.15 | 17.31 |
| Geneformer-v2-ridge | 22 | 1.921 [unavailable] | Holm p = 1 | 510.18 | 18.09 |
| GeneCompass-ridge | 23 | 1.937 [unavailable] | Holm p = 1 | 509.44 | 18.20 |
| UCE-33L-ridge | 24 | 1.971 [unavailable] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | 25 | 1.976 [unavailable] | Holm p = 1 | 510.18 | 17.17 |

#### Locked test, k = 0, paired Cas9

3 labs, 30 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MID | 1 | 1.000 [1.000, 1.000] |  | 350.75 | 8.98 |
| NetProp | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| ADD | 3 | 1.002 [0.424, 1.662] | Holm p = 1 | 350.35 | 8.28 |
| NG-MC | 4 | 1.008 [0.430, 1.669] | Holm p = 1 | 487.06 | 22.77 |
| Opal-v1-API-K562 | 5 | 1.086 [1.000, 1.261] | Holm p = 1 | 836.21 | 28.92 |
| scGPT-PCA-ridge | 6 | 1.251 [0.845, 1.743] | Holm p = 1 | 491.12 | 18.83 |
| AE-Linear | 7 | 1.275 [0.843, 1.753] | Holm p = 1 | 635.81 | 19.78 |
| Geneformer-104M-ridge | 8 | 1.361 [0.983, 1.891] | Holm p = 1 | 528.39 | 18.08 |
| SCimilarity-ridge | 9 | 1.366 [1.033, 1.762] | Holm p = 1 | 598.80 | 14.34 |
| MIN | 10 | 1.543 [0.901, 2.830] | Holm p = 1 | 351.06 | 8.22 |
| Singles-ridge | 11 | 1.641 [0.922, 2.725] | Holm p = 1 | 387.49 | 8.94 |
| CellGemma-A-token (embedding baseline) | 12 | 1.649 [1.362, 2.163] | Holm p = 1 | 652.75 | 13.98 |
| scBIG-module-ridge | 13 | 1.826 [0.971, 3.168] | Holm p = 1 | 461.85 | 13.89 |
| ESM2-ridge | 14 | 2.058 [1.327, 4.314] | Holm p = 1 | 505.91 | 17.05 |
| GenePT-ridge | 15 | 2.084 [1.305, 4.325] | Holm p = 1 | 518.05 | 16.77 |
| scPRINT-ridge | 16 | 2.085 [1.384, 4.319] | Holm p = 1 | 510.15 | 17.31 |
| scGPT-pancancer-ridge | 17 | 2.096 [1.408, 4.213] | Holm p = 1 | 508.79 | 17.48 |
| DeKegel-RF | 18 | 2.119 [1.236, 3.261] | Holm p = 1 | 495.46 | 114.06 |
| scGPT-human-ridge | 19 | 2.134 [1.409, 4.386] | Holm p = 1 | 510.16 | 17.02 |
| Geneformer-v2-ridge | 20 | 2.180 [1.426, 4.514] | Holm p = 1 | 510.18 | 18.09 |
| GenePert | 21 | 2.216 [1.112, 3.662] | Holm p = 1 | 887.64 | 249.22 |
| GeneCompass-ridge | 22 | 2.221 [1.431, 4.715] | Holm p = 1 | 509.44 | 18.20 |
| UCE-33L-ridge | 23 | 2.225 [1.437, 4.651] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | 24 | 2.233 [1.430, 4.736] | Holm p = 1 | 510.18 | 17.17 |
| GEARS-fitness | 25 | 2.618 [1.553, 6.000] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 5, Cas9

1 labs, 1 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| Singles-ridge | k-shot | 1 | 0.264 [unavailable] |  | 387.49 | 8.94 |
| ESM2-ridge | k-shot | 2 | 0.267 [unavailable] | Holm p = 1 | 505.91 | 17.05 |
| Geneformer-v2-ridge | k-shot | 3 | 0.269 [unavailable] | Holm p = 1 | 510.18 | 18.09 |
| scBIG-module-ridge | k-shot | 4 | 0.270 [unavailable] | Holm p = 1 | 461.85 | 13.89 |
| scGPT-pancancer-ridge | k-shot | 5 | 0.271 [unavailable] | Holm p = 1 | 508.79 | 17.48 |
| scGPT-human-ridge | k-shot | 5 | 0.271 [unavailable] | Holm p = 1 | 510.16 | 17.02 |
| UCE-33L-ridge | k-shot | 7 | 0.273 [unavailable] | Holm p = 1 | 509.94 | 17.98 |
| GeneCompass-ridge | k-shot | 7 | 0.273 [unavailable] | Holm p = 1 | 509.44 | 18.20 |
| scFoundation-ridge | k-shot | 9 | 0.275 [unavailable] | Holm p = 1 | 510.18 | 17.17 |
| scPRINT-ridge | k-shot | 10 | 0.277 [unavailable] | Holm p = 1 | 510.15 | 17.31 |
| ADD | k-shot | 11 | 0.278 [unavailable] | Holm p = 1 | 350.35 | 8.28 |
| NG-MC | k-shot | 11 | 0.278 [unavailable] | Holm p = 1 | 487.06 | 22.77 |
| AE-Linear | k-shot | 13 | 0.283 [unavailable] | Holm p = 1 | 635.81 | 19.78 |
| MID | k-shot | 14 | 0.291 [unavailable] | Holm p = 1 | 350.75 | 8.98 |
| GenePT-ridge | k-shot | 15 | 0.293 [unavailable] | Holm p = 1 | 518.05 | 16.77 |
| Opal-v1-API-K562 | k-shot | 16 | 0.294 [unavailable] | Holm p = 1 | 836.21 | 28.92 |
| Geneformer-104M-ridge | k-shot | 17 | 0.295 [unavailable] | Holm p = 1 | 528.39 | 18.08 |
| FS_LIN5_lam | k-shot | 18 | 0.297 [unavailable] | Holm p = 1 | 350.47 | 8.17 |
| SCimilarity-ridge | k-shot | 19 | 0.300 [unavailable] | Holm p = 1 | 598.80 | 14.34 |
| scGPT-PCA-ridge | k-shot | 20 | 0.308 [unavailable] | Holm p = 1 | 491.12 | 18.83 |
| MIN | k-shot | 21 | 0.311 [unavailable] | Holm p = 1 | 351.06 | 8.22 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 0.321 [unavailable] | Holm p = 1 | 652.75 | 13.98 |
| GenePert | k-shot | 23 | 0.329 [unavailable] | Holm p = 1 | 887.64 | 249.22 |
| DeKegel-RF | k-shot | 24 | 0.341 [unavailable] | Holm p = 1 | 495.46 | 114.06 |
| GEARS-fitness | k-shot | 25 | 0.565 [unavailable] | Holm p = 1 | 925.56 | 42.97 |
| NetProp | k-shot | 26 | 1.000 [unavailable] | Holm p = 1 | 364.56 | 104.00 |

#### Locked test, k = 5, paired Cas9

3 labs, 30 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.930 [0.635, 1.280] |  | 350.35 | 8.28 |
| NG-MC | k-shot | 2 | 0.968 [0.646, 1.364] | Holm p = 1 | 487.06 | 22.77 |
| MID | k-shot | 3 | 0.986 [0.787, 1.268] | Holm p = 1 | 350.75 | 8.98 |
| NetProp | k-shot | 4 | 1.000 [1.000, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| Singles-ridge | k-shot | 5 | 1.070 [0.898, 1.302] | Holm p = 1 | 387.49 | 8.94 |
| Opal-v1-API-K562 | k-shot | 6 | 1.074 [0.919, 1.279] | Holm p = 1 | 836.21 | 28.92 |
| UCE-33L-ridge | k-shot | 7 | 1.118 [0.981, 1.324] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | k-shot | 8 | 1.130 [0.992, 1.346] | Holm p = 1 | 510.18 | 17.17 |
| Geneformer-v2-ridge | k-shot | 9 | 1.174 [1.038, 1.366] | Holm p = 1 | 510.18 | 18.09 |
| scGPT-human-ridge | k-shot | 10 | 1.227 [1.085, 1.397] | Holm p = 1 | 510.16 | 17.02 |
| MIN | k-shot | 11 | 1.230 [1.002, 1.436] | Holm p = 1 | 351.06 | 8.22 |
| scGPT-pancancer-ridge | k-shot | 12 | 1.236 [1.083, 1.433] | Holm p = 1 | 508.79 | 17.48 |
| GeneCompass-ridge | k-shot | 13 | 1.293 [1.113, 1.435] | Holm p = 1 | 509.44 | 18.20 |
| AE-Linear | k-shot | 14 | 1.307 [1.088, 1.568] | Holm p = 1 | 635.81 | 19.78 |
| scGPT-PCA-ridge | k-shot | 15 | 1.357 [1.119, 1.544] | Holm p = 1 | 491.12 | 18.83 |
| Geneformer-104M-ridge | k-shot | 16 | 1.360 [1.149, 1.515] | Holm p = 1 | 528.39 | 18.08 |
| SCimilarity-ridge | k-shot | 17 | 1.384 [1.108, 1.648] | Holm p = 1 | 598.80 | 14.34 |
| ESM2-ridge | k-shot | 18 | 1.392 [1.204, 1.545] | Holm p = 1 | 505.91 | 17.05 |
| scPRINT-ridge | k-shot | 19 | 1.406 [1.200, 1.561] | Holm p = 1 | 510.15 | 17.31 |
| FS_LIN5_lam | k-shot | 20 | 1.416 [1.187, 1.667] | Holm p = 1 | 350.47 | 8.17 |
| scBIG-module-ridge | k-shot | 21 | 1.428 [1.159, 1.633] | Holm p = 1 | 461.85 | 13.89 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 1.485 [1.147, 1.766] | Holm p = 1 | 652.75 | 13.98 |
| GenePT-ridge | k-shot | 23 | 1.575 [1.323, 1.773] | Holm p = 1 | 518.05 | 16.77 |
| DeKegel-RF | k-shot | 24 | 1.940 [1.659, 2.258] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 25 | 2.218 [1.497, 2.950] | Holm p = 1 | 887.64 | 249.22 |
| GEARS-fitness | k-shot | 26 | 3.109 [2.173, 5.534] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 10, Cas9

1 labs, 1 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| scGPT-pancancer-ridge | k-shot | 1 | 0.279 [unavailable] |  | 508.79 | 17.48 |
| scPRINT-ridge | k-shot | 2 | 0.280 [unavailable] | Holm p = 1 | 510.15 | 17.31 |
| scGPT-human-ridge | k-shot | 3 | 0.283 [unavailable] | Holm p = 1 | 510.16 | 17.02 |
| Singles-ridge | k-shot | 4 | 0.291 [unavailable] | Holm p = 1 | 387.49 | 8.94 |
| GeneCompass-ridge | k-shot | 5 | 0.292 [unavailable] | Holm p = 1 | 509.44 | 18.20 |
| UCE-33L-ridge | k-shot | 5 | 0.292 [unavailable] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | k-shot | 5 | 0.292 [unavailable] | Holm p = 1 | 510.18 | 17.17 |
| Geneformer-v2-ridge | k-shot | 8 | 0.293 [unavailable] | Holm p = 1 | 510.18 | 18.09 |
| FS_LIN5_lam | k-shot | 9 | 0.295 [unavailable] | Holm p = 1 | 350.47 | 8.17 |
| ESM2-ridge | k-shot | 10 | 0.296 [unavailable] | Holm p = 1 | 505.91 | 17.05 |
| ADD | k-shot | 11 | 0.299 [unavailable] | Holm p = 1 | 350.35 | 8.28 |
| NG-MC | k-shot | 12 | 0.300 [unavailable] | Holm p = 1 | 487.06 | 22.77 |
| SCimilarity-ridge | k-shot | 13 | 0.301 [unavailable] | Holm p = 1 | 598.80 | 14.34 |
| MID | k-shot | 14 | 0.302 [unavailable] | Holm p = 1 | 350.75 | 8.98 |
| scBIG-module-ridge | k-shot | 15 | 0.303 [unavailable] | Holm p = 1 | 461.85 | 13.89 |
| Opal-v1-API-K562 | k-shot | 16 | 0.305 [unavailable] | Holm p = 1 | 836.21 | 28.92 |
| AE-Linear | k-shot | 16 | 0.305 [unavailable] | Holm p = 1 | 635.81 | 19.78 |
| GenePT-ridge | k-shot | 18 | 0.306 [unavailable] | Holm p = 1 | 518.05 | 16.77 |
| MIN | k-shot | 18 | 0.306 [unavailable] | Holm p = 1 | 351.06 | 8.22 |
| scGPT-PCA-ridge | k-shot | 20 | 0.312 [unavailable] | Holm p = 1 | 491.12 | 18.83 |
| Geneformer-104M-ridge | k-shot | 21 | 0.315 [unavailable] | Holm p = 1 | 528.39 | 18.08 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 0.316 [unavailable] | Holm p = 1 | 652.75 | 13.98 |
| DeKegel-RF | k-shot | 23 | 0.343 [unavailable] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 24 | 0.344 [unavailable] | Holm p = 1 | 887.64 | 249.22 |
| GEARS-fitness | k-shot | 25 | 0.481 [unavailable] | Holm p = 1 | 925.56 | 42.97 |
| NetProp | k-shot | 26 | 0.999 [unavailable] | Holm p = 1 | 364.56 | 104.00 |

#### Locked test, k = 10, paired Cas9

3 labs, 30 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.794 [0.543, 1.070] |  | 350.35 | 8.28 |
| MID | k-shot | 2 | 0.806 [0.569, 1.085] | Holm p = 1 | 350.75 | 8.98 |
| Singles-ridge | k-shot | 3 | 0.820 [0.577, 1.081] | Holm p = 1 | 387.49 | 8.94 |
| NG-MC | k-shot | 4 | 0.838 [0.554, 1.147] | Holm p = 1 | 487.06 | 22.77 |
| UCE-33L-ridge | k-shot | 5 | 0.854 [0.629, 1.103] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | k-shot | 6 | 0.871 [0.663, 1.100] | Holm p = 1 | 510.18 | 17.17 |
| Opal-v1-API-K562 | k-shot | 7 | 0.888 [0.748, 1.099] | Holm p = 1 | 836.21 | 28.92 |
| MIN | k-shot | 8 | 0.901 [0.755, 1.122] | Holm p = 1 | 351.06 | 8.22 |
| Geneformer-v2-ridge | k-shot | 9 | 0.912 [0.723, 1.143] | Holm p = 1 | 510.18 | 18.09 |
| scGPT-pancancer-ridge | k-shot | 10 | 0.960 [0.788, 1.187] | Holm p = 1 | 508.79 | 17.48 |
| GeneCompass-ridge | k-shot | 11 | 0.973 [0.855, 1.149] | Holm p = 1 | 509.44 | 18.20 |
| FS_LIN5_lam | k-shot | 12 | 0.978 [0.867, 1.123] | Holm p = 1 | 350.47 | 8.17 |
| scGPT-human-ridge | k-shot | 13 | 0.984 [0.870, 1.155] | Holm p = 1 | 510.16 | 17.02 |
| NetProp | k-shot | 14 | 1.000 [0.999, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| scPRINT-ridge | k-shot | 15 | 1.095 [0.978, 1.224] | Holm p = 1 | 510.15 | 17.31 |
| AE-Linear | k-shot | 16 | 1.100 [0.941, 1.290] | Holm p = 1 | 635.81 | 19.78 |
| ESM2-ridge | k-shot | 17 | 1.101 [0.996, 1.226] | Holm p = 1 | 505.91 | 17.05 |
| scGPT-PCA-ridge | k-shot | 18 | 1.130 [0.977, 1.288] | Holm p = 1 | 491.12 | 18.83 |
| Geneformer-104M-ridge | k-shot | 19 | 1.145 [0.991, 1.261] | Holm p = 1 | 528.39 | 18.08 |
| scBIG-module-ridge | k-shot | 20 | 1.181 [0.980, 1.341] | Holm p = 1 | 461.85 | 13.89 |
| SCimilarity-ridge | k-shot | 21 | 1.193 [0.957, 1.462] | Holm p = 1 | 598.80 | 14.34 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 1.251 [0.971, 1.457] | Holm p = 1 | 652.75 | 13.98 |
| GenePT-ridge | k-shot | 23 | 1.273 [1.099, 1.404] | Holm p = 1 | 518.05 | 16.77 |
| DeKegel-RF | k-shot | 24 | 1.782 [1.472, 2.069] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 25 | 1.873 [1.279, 2.623] | Holm p = 1 | 887.64 | 249.22 |
| GEARS-fitness | k-shot | 26 | 2.825 [1.936, 5.192] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 20, Cas9

1 labs, 1 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| scGPT-human-ridge | k-shot | 1 | 0.183 [unavailable] |  | 510.16 | 17.02 |
| ESM2-ridge | k-shot | 1 | 0.183 [unavailable] | Holm p = 1 | 505.91 | 17.05 |
| Geneformer-v2-ridge | k-shot | 3 | 0.186 [unavailable] | Holm p = 1 | 510.18 | 18.09 |
| FS_LIN5_lam | k-shot | 3 | 0.186 [unavailable] | Holm p = 1 | 350.47 | 8.17 |
| scGPT-pancancer-ridge | k-shot | 3 | 0.186 [unavailable] | Holm p = 1 | 508.79 | 17.48 |
| Singles-ridge | k-shot | 3 | 0.186 [unavailable] | Holm p = 1 | 387.49 | 8.94 |
| scPRINT-ridge | k-shot | 3 | 0.186 [unavailable] | Holm p = 1 | 510.15 | 17.31 |
| UCE-33L-ridge | k-shot | 3 | 0.186 [unavailable] | Holm p = 1 | 509.94 | 17.98 |
| ADD | k-shot | 9 | 0.187 [unavailable] | Holm p = 1 | 350.35 | 8.28 |
| MID | k-shot | 9 | 0.187 [unavailable] | Holm p = 1 | 350.75 | 8.98 |
| MIN | k-shot | 11 | 0.188 [unavailable] | Holm p = 1 | 351.06 | 8.22 |
| GeneCompass-ridge | k-shot | 11 | 0.188 [unavailable] | Holm p = 1 | 509.44 | 18.20 |
| Opal-v1-API-K562 | k-shot | 13 | 0.191 [unavailable] | Holm p = 1 | 836.21 | 28.92 |
| NG-MC | k-shot | 13 | 0.191 [unavailable] | Holm p = 1 | 487.06 | 22.77 |
| GenePT-ridge | k-shot | 13 | 0.191 [unavailable] | Holm p = 1 | 518.05 | 16.77 |
| scFoundation-ridge | k-shot | 16 | 0.192 [unavailable] | Holm p = 1 | 510.18 | 17.17 |
| SCimilarity-ridge | k-shot | 17 | 0.193 [unavailable] | Holm p = 1 | 598.80 | 14.34 |
| Geneformer-104M-ridge | k-shot | 17 | 0.193 [unavailable] | Holm p = 1 | 528.39 | 18.08 |
| AE-Linear | k-shot | 19 | 0.197 [unavailable] | Holm p = 1 | 635.81 | 19.78 |
| scBIG-module-ridge | k-shot | 20 | 0.198 [unavailable] | Holm p = 1 | 461.85 | 13.89 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.203 [unavailable] | Holm p = 1 | 652.75 | 13.98 |
| scGPT-PCA-ridge | k-shot | 22 | 0.207 [unavailable] | Holm p = 1 | 491.12 | 18.83 |
| DeKegel-RF | k-shot | 23 | 0.217 [unavailable] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 24 | 0.227 [unavailable] | Holm p = 1 | 887.64 | 249.22 |
| GEARS-fitness | k-shot | 25 | 0.342 [unavailable] | Holm p = 1 | 925.56 | 42.97 |
| NetProp | k-shot | 26 | 0.999 [unavailable] | Holm p = 1 | 364.56 | 104.00 |

#### Locked test, k = 20, paired Cas9

3 labs, 30 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| Singles-ridge | k-shot | 1 | 0.717 [0.518, 0.946] |  | 387.49 | 8.94 |
| ADD | k-shot | 2 | 0.721 [0.532, 0.943] | Holm p = 1 | 350.35 | 8.28 |
| MID | k-shot | 3 | 0.724 [0.537, 0.950] | Holm p = 1 | 350.75 | 8.98 |
| FS_LIN5_lam | k-shot | 4 | 0.735 [0.550, 0.965] | Holm p = 1 | 350.47 | 8.17 |
| UCE-33L-ridge | k-shot | 5 | 0.744 [0.562, 0.962] | Holm p = 1 | 509.94 | 17.98 |
| MIN | k-shot | 6 | 0.754 [0.598, 0.961] | Holm p = 1 | 351.06 | 8.22 |
| NG-MC | k-shot | 7 | 0.757 [0.536, 1.005] | Holm p = 1 | 487.06 | 22.77 |
| scFoundation-ridge | k-shot | 7 | 0.757 [0.598, 0.955] | Holm p = 1 | 510.18 | 17.17 |
| Geneformer-v2-ridge | k-shot | 9 | 0.789 [0.641, 0.988] | Holm p = 1 | 510.18 | 18.09 |
| Opal-v1-API-K562 | k-shot | 10 | 0.791 [0.689, 0.962] | Holm p = 1 | 836.21 | 28.92 |
| GeneCompass-ridge | k-shot | 11 | 0.833 [0.725, 1.009] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-human-ridge | k-shot | 12 | 0.841 [0.724, 1.019] | Holm p = 1 | 510.16 | 17.02 |
| scGPT-pancancer-ridge | k-shot | 13 | 0.871 [0.758, 1.039] | Holm p = 1 | 508.79 | 17.48 |
| scPRINT-ridge | k-shot | 14 | 0.928 [0.819, 1.073] | Holm p = 1 | 510.15 | 17.31 |
| ESM2-ridge | k-shot | 15 | 0.973 [0.854, 1.083] | Holm p = 1 | 505.91 | 17.05 |
| AE-Linear | k-shot | 16 | 0.989 [0.823, 1.142] | Holm p = 1 | 635.81 | 19.78 |
| NetProp | k-shot | 17 | 0.999 [0.998, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| scGPT-PCA-ridge | k-shot | 18 | 1.017 [0.850, 1.167] | Holm p = 1 | 491.12 | 18.83 |
| scBIG-module-ridge | k-shot | 19 | 1.019 [0.831, 1.163] | Holm p = 1 | 461.85 | 13.89 |
| SCimilarity-ridge | k-shot | 20 | 1.037 [0.833, 1.258] | Holm p = 1 | 598.80 | 14.34 |
| Geneformer-104M-ridge | k-shot | 21 | 1.042 [0.858, 1.219] | Holm p = 1 | 528.39 | 18.08 |
| GenePT-ridge | k-shot | 22 | 1.113 [0.922, 1.258] | Holm p = 1 | 518.05 | 16.77 |
| CellGemma-A-token (embedding baseline) | k-shot | 23 | 1.117 [0.846, 1.343] | Holm p = 1 | 652.75 | 13.98 |
| DeKegel-RF | k-shot | 24 | 1.507 [1.246, 1.758] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 25 | 1.707 [1.104, 2.602] | Holm p = 1 | 887.64 | 249.22 |
| GEARS-fitness | k-shot | 26 | 2.363 [1.626, 4.309] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 50, Cas9

1 labs, 1 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| scGPT-human-ridge | k-shot | 1 | 0.145 [unavailable] |  | 510.16 | 17.02 |
| Singles-ridge | k-shot | 1 | 0.145 [unavailable] | Holm p = 1 | 387.49 | 8.94 |
| ADD | k-shot | 1 | 0.145 [unavailable] | Holm p = 1 | 350.35 | 8.28 |
| FS_LIN5_lam | k-shot | 4 | 0.146 [unavailable] | Holm p = 1 | 350.47 | 8.17 |
| MID | k-shot | 4 | 0.146 [unavailable] | Holm p = 1 | 350.75 | 8.98 |
| UCE-33L-ridge | k-shot | 4 | 0.146 [unavailable] | Holm p = 1 | 509.94 | 17.98 |
| MIN | k-shot | 4 | 0.146 [unavailable] | Holm p = 1 | 351.06 | 8.22 |
| scFoundation-ridge | k-shot | 4 | 0.146 [unavailable] | Holm p = 1 | 510.18 | 17.17 |
| Geneformer-v2-ridge | k-shot | 9 | 0.147 [unavailable] | Holm p = 1 | 510.18 | 18.09 |
| NG-MC | k-shot | 9 | 0.147 [unavailable] | Holm p = 1 | 487.06 | 22.77 |
| scGPT-pancancer-ridge | k-shot | 9 | 0.147 [unavailable] | Holm p = 1 | 508.79 | 17.48 |
| ESM2-ridge | k-shot | 9 | 0.147 [unavailable] | Holm p = 1 | 505.91 | 17.05 |
| GeneCompass-ridge | k-shot | 13 | 0.148 [unavailable] | Holm p = 1 | 509.44 | 18.20 |
| Opal-v1-API-K562 | k-shot | 14 | 0.149 [unavailable] | Holm p = 1 | 836.21 | 28.92 |
| scPRINT-ridge | k-shot | 15 | 0.150 [unavailable] | Holm p = 1 | 510.15 | 17.31 |
| GenePT-ridge | k-shot | 15 | 0.150 [unavailable] | Holm p = 1 | 518.05 | 16.77 |
| AE-Linear | k-shot | 17 | 0.151 [unavailable] | Holm p = 1 | 635.81 | 19.78 |
| SCimilarity-ridge | k-shot | 17 | 0.151 [unavailable] | Holm p = 1 | 598.80 | 14.34 |
| Geneformer-104M-ridge | k-shot | 19 | 0.153 [unavailable] | Holm p = 1 | 528.39 | 18.08 |
| scBIG-module-ridge | k-shot | 19 | 0.153 [unavailable] | Holm p = 1 | 461.85 | 13.89 |
| scGPT-PCA-ridge | k-shot | 21 | 0.158 [unavailable] | Holm p = 1 | 491.12 | 18.83 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 0.161 [unavailable] | Holm p = 1 | 652.75 | 13.98 |
| DeKegel-RF | k-shot | 23 | 0.168 [unavailable] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 24 | 0.170 [unavailable] | Holm p = 1 | 887.64 | 249.22 |
| GEARS-fitness | k-shot | 25 | 0.295 [unavailable] | Holm p = 1 | 925.56 | 42.97 |
| NetProp | k-shot | 26 | 0.997 [unavailable] | Holm p = 1 | 364.56 | 104.00 |

#### Locked test, k = 50, paired Cas9

3 labs, 30 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.627 [0.450, 0.834] |  | 350.35 | 8.28 |
| Singles-ridge | k-shot | 2 | 0.628 [0.452, 0.835] | Holm p = 1 | 387.49 | 8.94 |
| MID | k-shot | 3 | 0.630 [0.454, 0.836] | Holm p = 1 | 350.75 | 8.98 |
| MIN | k-shot | 4 | 0.636 [0.465, 0.839] | Holm p = 1 | 351.06 | 8.22 |
| FS_LIN5_lam | k-shot | 5 | 0.638 [0.468, 0.841] | Holm p = 1 | 350.47 | 8.17 |
| UCE-33L-ridge | k-shot | 6 | 0.651 [0.486, 0.852] | Holm p = 1 | 509.94 | 17.98 |
| NG-MC | k-shot | 7 | 0.664 [0.465, 0.890] | Holm p = 1 | 487.06 | 22.77 |
| scFoundation-ridge | k-shot | 8 | 0.669 [0.527, 0.848] | Holm p = 1 | 510.18 | 17.17 |
| Geneformer-v2-ridge | k-shot | 9 | 0.702 [0.585, 0.878] | Holm p = 1 | 510.18 | 18.09 |
| Opal-v1-API-K562 | k-shot | 10 | 0.703 [0.612, 0.852] | Holm p = 1 | 836.21 | 28.92 |
| GeneCompass-ridge | k-shot | 11 | 0.734 [0.637, 0.895] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-human-ridge | k-shot | 12 | 0.751 [0.656, 0.905] | Holm p = 1 | 510.16 | 17.02 |
| scGPT-pancancer-ridge | k-shot | 13 | 0.754 [0.654, 0.922] | Holm p = 1 | 508.79 | 17.48 |
| scPRINT-ridge | k-shot | 14 | 0.834 [0.731, 0.949] | Holm p = 1 | 510.15 | 17.31 |
| ESM2-ridge | k-shot | 15 | 0.860 [0.754, 0.958] | Holm p = 1 | 505.91 | 17.05 |
| AE-Linear | k-shot | 16 | 0.861 [0.719, 1.006] | Holm p = 1 | 635.81 | 19.78 |
| scGPT-PCA-ridge | k-shot | 17 | 0.889 [0.745, 1.027] | Holm p = 1 | 491.12 | 18.83 |
| scBIG-module-ridge | k-shot | 18 | 0.894 [0.723, 1.038] | Holm p = 1 | 461.85 | 13.89 |
| Geneformer-104M-ridge | k-shot | 19 | 0.909 [0.757, 1.033] | Holm p = 1 | 528.39 | 18.08 |
| SCimilarity-ridge | k-shot | 20 | 0.916 [0.736, 1.101] | Holm p = 1 | 598.80 | 14.34 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.961 [0.744, 1.133] | Holm p = 1 | 652.75 | 13.98 |
| GenePT-ridge | k-shot | 22 | 0.969 [0.810, 1.097] | Holm p = 1 | 518.05 | 16.77 |
| NetProp | k-shot | 23 | 0.998 [0.996, 0.999] | Holm p = 1 | 364.56 | 104.00 |
| DeKegel-RF | k-shot | 24 | 1.354 [1.097, 1.589] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 25 | 1.449 [0.972, 2.009] | Holm p = 1 | 887.64 | 249.22 |
| GEARS-fitness | k-shot | 26 | 2.079 [1.468, 3.598] | Holm p = 1 | 925.56 | 42.97 |

</details>

<details>
<summary>Single-effect variance by track and budget</summary>

#### Development, k = 0, high

17 labs, 17 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MID | 1 | 1.000 [1.000, 1.000] |  | 558.13 | 27.03 |
| NetProp | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| MIN | 3 | 1.057 [0.717, 1.539] | Holm p = 1 | 558.55 | 26.67 |
| Opal-v1-API-K562 | 4 | 1.082 [0.923, 1.302] | Holm p = 1 | 1071.80 | 33.64 |
| Singles-ridge | 5 | 1.336 [1.076, 1.705] | Holm p = 1 | 559.36 | 25.59 |
| scBIG-module-ridge | 6 | 1.351 [1.084, 1.733] | Holm p = 1 | 632.45 | 25.75 |
| ADD | 7 | 1.462 [1.105, 1.946] | Holm p = 1 | 557.59 | 26.77 |
| GEARS-fitness | 8 | 1.482 [1.107, 2.037] | Holm p = 1 | 1211.15 | 255.48 |
| CellGemma-A-token (embedding baseline) | 9 | 1.506 [1.262, 1.825] | Holm p = 0.0361328 | 803.91 | 37.48 |
| Geneformer-104M-ridge | 10 | 1.532 [1.123, 2.112] | Holm p = 1 | 686.70 | 44.47 |
| SCimilarity-ridge | 11 | 1.600 [1.200, 2.173] | Holm p = 1 | 750.58 | 34.58 |
| UCE-33L-ridge | 12 | 1.625 [1.258, 2.132] | Holm p = 0.825439 | 690.81 | 41.06 |
| NG-MC | 13 | 1.629 [1.324, 2.041] | Holm p = 0.115845 | 641.63 | 169.44 |
| GeneCompass-ridge | 14 | 1.640 [1.260, 2.167] | Holm p = 0.825439 | 692.88 | 40.02 |
| scFoundation-ridge | 15 | 1.644 [1.248, 2.203] | Holm p = 1 | 692.50 | 34.69 |
| ESM2-ridge | 16 | 1.657 [1.313, 2.143] | Holm p = 0.0181885 | 690.54 | 39.58 |
| scGPT-human-ridge | 17 | 1.661 [1.293, 2.175] | Holm p = 0.282669 | 691.59 | 42.08 |
| scGPT-pancancer-ridge | 17 | 1.661 [1.288, 2.181] | Holm p = 0.345459 | 691.89 | 42.50 |
| Geneformer-v2-ridge | 19 | 1.668 [1.292, 2.221] | Holm p = 0.390182 | 693.59 | 40.23 |
| scGPT-PCA-ridge | 20 | 1.690 [1.272, 2.295] | Holm p = 0.71521 | 666.01 | 42.83 |
| scPRINT-ridge | 21 | 1.751 [1.367, 2.302] | Holm p = 0.0448608 | 691.91 | 33.52 |
| AE-Linear | 22 | 1.771 [1.355, 2.349] | Holm p = 0.183929 | 791.33 | 67.88 |
| GenePT-ridge | 23 | 1.798 [1.367, 2.439] | Holm p = 0.00915527 | 714.34 | 39.86 |
| GenePert | 24 | 2.006 [1.488, 2.758] | Holm p = 0.128326 | 2334.18 | 165.45 |
| DeKegel-RF | 25 | 2.030 [1.361, 3.056] | Holm p = 1 | 705.08 | 236.80 |

#### Development, k = 0, low

17 labs, 17 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MIN | 1 | 0.999 [0.689, 1.414] |  | 558.55 | 26.67 |
| MID | 2 | 1.000 [1.000, 1.000] | Holm p = 1 | 558.13 | 27.03 |
| NetProp | 2 | 1.000 [1.000, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| GeneCompass-ridge | 4 | 1.438 [1.031, 2.013] | Holm p = 1 | 692.88 | 40.02 |
| ADD | 5 | 1.442 [1.046, 2.027] | Holm p = 1 | 557.59 | 26.77 |
| NG-MC | 6 | 1.462 [1.103, 1.976] | Holm p = 1 | 641.63 | 169.44 |
| Opal-v1-API-K562 | 6 | 1.462 [1.050, 2.154] | Holm p = 1 | 1071.80 | 33.64 |
| scGPT-human-ridge | 8 | 1.524 [1.073, 2.193] | Holm p = 1 | 691.59 | 42.08 |
| CellGemma-A-token (embedding baseline) | 9 | 1.562 [1.306, 1.872] | Holm p = 1 | 803.91 | 37.48 |
| scFoundation-ridge | 10 | 1.595 [1.162, 2.234] | Holm p = 1 | 692.50 | 34.69 |
| UCE-33L-ridge | 11 | 1.598 [1.184, 2.210] | Holm p = 1 | 690.81 | 41.06 |
| scPRINT-ridge | 12 | 1.599 [1.104, 2.383] | Holm p = 1 | 691.91 | 33.52 |
| scGPT-pancancer-ridge | 13 | 1.615 [1.169, 2.253] | Holm p = 1 | 691.89 | 42.50 |
| Geneformer-v2-ridge | 14 | 1.621 [1.183, 2.288] | Holm p = 1 | 693.59 | 40.23 |
| SCimilarity-ridge | 15 | 1.667 [1.212, 2.285] | Holm p = 1 | 750.58 | 34.58 |
| Singles-ridge | 16 | 1.674 [1.215, 2.325] | Holm p = 1 | 559.36 | 25.59 |
| scGPT-PCA-ridge | 17 | 1.699 [1.230, 2.354] | Holm p = 1 | 666.01 | 42.83 |
| Geneformer-104M-ridge | 18 | 1.725 [1.271, 2.374] | Holm p = 1 | 686.70 | 44.47 |
| scBIG-module-ridge | 19 | 1.761 [1.274, 2.462] | Holm p = 1 | 632.45 | 25.75 |
| GEARS-fitness | 20 | 1.828 [1.269, 2.631] | Holm p = 0.621857 | 1211.15 | 255.48 |
| ESM2-ridge | 21 | 1.843 [1.325, 2.659] | Holm p = 1 | 690.54 | 39.58 |
| GenePT-ridge | 22 | 1.899 [1.309, 2.823] | Holm p = 1 | 714.34 | 39.86 |
| AE-Linear | 23 | 1.996 [1.483, 2.717] | Holm p = 1 | 791.33 | 67.88 |
| GenePert | 24 | 2.395 [1.683, 3.432] | Holm p = 1 | 2334.18 | 165.45 |
| DeKegel-RF | 25 | 2.483 [1.650, 3.739] | Holm p = 1 | 705.08 | 236.80 |

#### Development, k = 0, mid

17 labs, 17 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MID | 1 | 1.000 [1.000, 1.000] |  | 558.13 | 27.03 |
| NetProp | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| MIN | 3 | 1.035 [0.777, 1.393] | Holm p = 1 | 558.55 | 26.67 |
| Opal-v1-API-K562 | 4 | 1.161 [1.025, 1.376] | Holm p = 1 | 1071.80 | 33.64 |
| Singles-ridge | 5 | 1.231 [0.957, 1.593] | Holm p = 1 | 559.36 | 25.59 |
| scBIG-module-ridge | 6 | 1.253 [0.969, 1.635] | Holm p = 1 | 632.45 | 25.75 |
| ADD | 7 | 1.280 [0.956, 1.715] | Holm p = 1 | 557.59 | 26.77 |
| Geneformer-104M-ridge | 8 | 1.283 [0.919, 1.788] | Holm p = 1 | 686.70 | 44.47 |
| NG-MC | 9 | 1.307 [1.001, 1.725] | Holm p = 1 | 641.63 | 169.44 |
| SCimilarity-ridge | 10 | 1.320 [0.976, 1.796] | Holm p = 1 | 750.58 | 34.58 |
| scGPT-PCA-ridge | 11 | 1.366 [1.020, 1.876] | Holm p = 1 | 666.01 | 42.83 |
| CellGemma-A-token (embedding baseline) | 12 | 1.374 [1.141, 1.691] | Holm p = 0.919968 | 803.91 | 37.48 |
| UCE-33L-ridge | 13 | 1.402 [1.111, 1.768] | Holm p = 1 | 690.81 | 41.06 |
| scGPT-pancancer-ridge | 14 | 1.405 [1.106, 1.761] | Holm p = 1 | 691.89 | 42.50 |
| scFoundation-ridge | 15 | 1.406 [1.125, 1.753] | Holm p = 1 | 692.50 | 34.69 |
| GeneCompass-ridge | 16 | 1.418 [1.102, 1.848] | Holm p = 1 | 692.88 | 40.02 |
| Geneformer-v2-ridge | 17 | 1.438 [1.158, 1.810] | Holm p = 1 | 693.59 | 40.23 |
| scGPT-human-ridge | 18 | 1.456 [1.154, 1.858] | Holm p = 1 | 691.59 | 42.08 |
| ESM2-ridge | 19 | 1.476 [1.164, 1.900] | Holm p = 1 | 690.54 | 39.58 |
| scPRINT-ridge | 20 | 1.504 [1.188, 1.932] | Holm p = 0.319366 | 691.91 | 33.52 |
| AE-Linear | 21 | 1.506 [1.133, 2.024] | Holm p = 1 | 791.33 | 67.88 |
| GEARS-fitness | 22 | 1.557 [1.115, 2.232] | Holm p = 1 | 1211.15 | 255.48 |
| GenePT-ridge | 23 | 1.589 [1.202, 2.151] | Holm p = 1 | 714.34 | 39.86 |
| GenePert | 24 | 1.638 [1.164, 2.266] | Holm p = 1 | 2334.18 | 165.45 |
| DeKegel-RF | 25 | 1.664 [1.154, 2.487] | Holm p = 1 | 705.08 | 236.80 |

#### Development, k = 0, unknown

17 labs, 17 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MID | 1 | 1.000 [1.000, 1.000] |  | 558.13 | 27.03 |
| NetProp | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| Opal-v1-API-K562 | 3 | 1.001 [1.000, 1.001] | Holm p = 1 | 1071.80 | 33.64 |
| MIN | 4 | 1.294 [0.937, 1.836] | Holm p = 1 | 558.55 | 26.67 |
| ADD | 5 | 1.499 [1.058, 2.058] | Holm p = 1 | 557.59 | 26.77 |
| NG-MC | 6 | 1.564 [1.104, 2.136] | Holm p = 1 | 641.63 | 169.44 |
| CellGemma-A-token (embedding baseline) | 7 | 1.807 [1.491, 2.199] | Holm p = 0.00909424 | 803.91 | 37.48 |
| SCimilarity-ridge | 8 | 1.844 [1.290, 2.528] | Holm p = 0.855225 | 750.58 | 34.58 |
| Geneformer-104M-ridge | 9 | 1.846 [1.250, 2.618] | Holm p = 1 | 686.70 | 44.47 |
| AE-Linear | 10 | 1.862 [1.302, 2.531] | Holm p = 0.871048 | 791.33 | 67.88 |
| scGPT-PCA-ridge | 11 | 1.875 [1.303, 2.648] | Holm p = 0.919006 | 666.01 | 42.83 |
| Singles-ridge | 12 | 1.901 [1.339, 2.707] | Holm p = 0.871048 | 559.36 | 25.59 |
| scFoundation-ridge | 13 | 1.917 [1.366, 2.702] | Holm p = 0.628113 | 692.50 | 34.69 |
| UCE-33L-ridge | 14 | 1.940 [1.390, 2.747] | Holm p = 0.462738 | 690.81 | 41.06 |
| GeneCompass-ridge | 15 | 1.943 [1.378, 2.773] | Holm p = 0.600739 | 692.88 | 40.02 |
| scGPT-human-ridge | 16 | 2.003 [1.417, 2.888] | Holm p = 0.365311 | 691.59 | 42.08 |
| Geneformer-v2-ridge | 17 | 2.013 [1.446, 2.871] | Holm p = 0.230713 | 693.59 | 40.23 |
| scGPT-pancancer-ridge | 18 | 2.018 [1.424, 2.912] | Holm p = 0.333252 | 691.89 | 42.50 |
| scBIG-module-ridge | 19 | 2.023 [1.416, 2.894] | Holm p = 0.460205 | 632.45 | 25.75 |
| scPRINT-ridge | 20 | 2.084 [1.446, 3.118] | Holm p = 0.225342 | 691.91 | 33.52 |
| ESM2-ridge | 21 | 2.139 [1.548, 2.973] | Holm p = 0.0444031 | 690.54 | 39.58 |
| GEARS-fitness | 22 | 2.191 [1.492, 3.260] | Holm p = 0.273743 | 1211.15 | 255.48 |
| GenePT-ridge | 23 | 2.388 [1.633, 3.555] | Holm p = 0.0403748 | 714.34 | 39.86 |
| GenePert | 24 | 2.450 [1.552, 3.620] | Holm p = 0.397293 | 2334.18 | 165.45 |
| DeKegel-RF | 25 | 3.081 [1.798, 5.137] | Holm p = 0.389648 | 705.08 | 236.80 |

#### Development, k = 5, high

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MID | k-shot | 1 | 0.894 [0.627, 1.272] |  | 558.13 | 27.03 |
| MIN | k-shot | 2 | 0.937 [0.669, 1.328] | Holm p = 1 | 558.55 | 26.67 |
| ADD | k-shot | 3 | 0.955 [0.637, 1.391] | Holm p = 1 | 557.59 | 26.77 |
| Singles-ridge | k-shot | 4 | 0.974 [0.684, 1.367] | Holm p = 1 | 559.36 | 25.59 |
| UCE-33L-ridge | k-shot | 5 | 0.978 [0.696, 1.378] | Holm p = 1 | 690.81 | 41.06 |
| NetProp | k-shot | 6 | 0.999 [0.998, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| scFoundation-ridge | k-shot | 7 | 1.002 [0.727, 1.381] | Holm p = 1 | 692.50 | 34.69 |
| scBIG-module-ridge | k-shot | 8 | 1.014 [0.733, 1.413] | Holm p = 1 | 632.45 | 25.75 |
| scGPT-human-ridge | k-shot | 8 | 1.014 [0.734, 1.401] | Holm p = 1 | 691.59 | 42.08 |
| FS_LIN5_lam | k-shot | 10 | 1.032 [0.709, 1.503] | Holm p = 1 | 558.29 | 26.88 |
| Geneformer-v2-ridge | k-shot | 11 | 1.034 [0.752, 1.427] | Holm p = 1 | 693.59 | 40.23 |
| Geneformer-104M-ridge | k-shot | 12 | 1.035 [0.723, 1.463] | Holm p = 1 | 686.70 | 44.47 |
| Opal-v1-API-K562 | k-shot | 12 | 1.035 [0.687, 1.545] | Holm p = 1 | 1071.80 | 33.64 |
| GeneCompass-ridge | k-shot | 14 | 1.043 [0.769, 1.428] | Holm p = 1 | 692.88 | 40.02 |
| scGPT-pancancer-ridge | k-shot | 15 | 1.076 [0.785, 1.472] | Holm p = 1 | 691.89 | 42.50 |
| scPRINT-ridge | k-shot | 16 | 1.101 [0.805, 1.516] | Holm p = 1 | 691.91 | 33.52 |
| ESM2-ridge | k-shot | 17 | 1.109 [0.827, 1.499] | Holm p = 1 | 690.54 | 39.58 |
| SCimilarity-ridge | k-shot | 18 | 1.129 [0.806, 1.563] | Holm p = 1 | 750.58 | 34.58 |
| CellGemma-A-token (embedding baseline) | k-shot | 19 | 1.178 [0.901, 1.562] | Holm p = 1 | 803.91 | 37.48 |
| scGPT-PCA-ridge | k-shot | 20 | 1.199 [0.905, 1.571] | Holm p = 0.014328 | 666.01 | 42.83 |
| AE-Linear | k-shot | 21 | 1.211 [0.892, 1.638] | Holm p = 0.0189209 | 791.33 | 67.88 |
| NG-MC | k-shot | 21 | 1.211 [0.899, 1.655] | Holm p = 0.0234985 | 641.63 | 169.44 |
| GenePT-ridge | k-shot | 23 | 1.255 [0.951, 1.647] | Holm p = 0.0373535 | 714.34 | 39.86 |
| GenePert | k-shot | 24 | 1.577 [1.226, 2.070] | Holm p = 0.00979614 | 2334.18 | 165.45 |
| GEARS-fitness | k-shot | 25 | 1.711 [1.317, 2.277] | Holm p = 0.0935669 | 1211.15 | 255.48 |
| DeKegel-RF | k-shot | 26 | 1.794 [1.271, 2.516] | Holm p = 1 | 705.08 | 236.80 |

#### Development, k = 5, low

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MID | k-shot | 1 | 0.844 [0.518, 1.270] |  | 558.13 | 27.03 |
| ADD | k-shot | 2 | 0.858 [0.483, 1.374] | Holm p = 1 | 557.59 | 26.77 |
| MIN | k-shot | 3 | 0.884 [0.581, 1.327] | Holm p = 1 | 558.55 | 26.67 |
| GeneCompass-ridge | k-shot | 4 | 0.934 [0.556, 1.498] | Holm p = 1 | 692.88 | 40.02 |
| Singles-ridge | k-shot | 5 | 0.937 [0.574, 1.441] | Holm p = 1 | 559.36 | 25.59 |
| FS_LIN5_lam | k-shot | 6 | 0.974 [0.612, 1.477] | Holm p = 1 | 558.29 | 26.88 |
| NetProp | k-shot | 7 | 0.999 [0.998, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| NG-MC | k-shot | 8 | 1.002 [0.667, 1.428] | Holm p = 0.304016 | 641.63 | 169.44 |
| SCimilarity-ridge | k-shot | 9 | 1.023 [0.612, 1.614] | Holm p = 1 | 750.58 | 34.58 |
| scGPT-PCA-ridge | k-shot | 10 | 1.029 [0.653, 1.565] | Holm p = 1 | 666.01 | 42.83 |
| scBIG-module-ridge | k-shot | 11 | 1.038 [0.648, 1.638] | Holm p = 1 | 632.45 | 25.75 |
| UCE-33L-ridge | k-shot | 12 | 1.045 [0.638, 1.578] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 13 | 1.095 [0.712, 1.604] | Holm p = 1 | 692.50 | 34.69 |
| Geneformer-104M-ridge | k-shot | 13 | 1.095 [0.737, 1.604] | Holm p = 1 | 686.70 | 44.47 |
| Geneformer-v2-ridge | k-shot | 15 | 1.098 [0.699, 1.647] | Holm p = 1 | 693.59 | 40.23 |
| scGPT-human-ridge | k-shot | 16 | 1.117 [0.780, 1.594] | Holm p = 1 | 691.59 | 42.08 |
| scGPT-pancancer-ridge | k-shot | 17 | 1.129 [0.705, 1.734] | Holm p = 1 | 691.89 | 42.50 |
| AE-Linear | k-shot | 18 | 1.150 [0.759, 1.731] | Holm p = 1 | 791.33 | 67.88 |
| Opal-v1-API-K562 | k-shot | 19 | 1.204 [0.637, 2.295] | Holm p = 1 | 1071.80 | 33.64 |
| scPRINT-ridge | k-shot | 20 | 1.237 [0.884, 1.738] | Holm p = 0.0193481 | 691.91 | 33.52 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 1.247 [0.910, 1.712] | Holm p = 0.555908 | 803.91 | 37.48 |
| ESM2-ridge | k-shot | 22 | 1.341 [0.906, 1.936] | Holm p = 0.0380859 | 690.54 | 39.58 |
| GenePT-ridge | k-shot | 23 | 1.392 [0.902, 2.053] | Holm p = 0.00979614 | 714.34 | 39.86 |
| GenePert | k-shot | 24 | 1.630 [1.069, 2.416] | Holm p = 0.0608978 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 2.001 [1.402, 2.822] | Holm p = 0.033432 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 2.207 [1.509, 3.305] | Holm p = 0.00495911 | 1211.15 | 255.48 |

#### Development, k = 5, mid

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.732 [0.421, 1.078] |  | 557.59 | 26.77 |
| MID | k-shot | 2 | 0.756 [0.493, 1.033] | Holm p = 1 | 558.13 | 27.03 |
| Singles-ridge | k-shot | 3 | 0.778 [0.519, 1.071] | Holm p = 1 | 559.36 | 25.59 |
| UCE-33L-ridge | k-shot | 4 | 0.791 [0.517, 1.096] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 5 | 0.813 [0.568, 1.102] | Holm p = 1 | 692.50 | 34.69 |
| scBIG-module-ridge | k-shot | 6 | 0.821 [0.550, 1.124] | Holm p = 1 | 632.45 | 25.75 |
| MIN | k-shot | 7 | 0.823 [0.591, 1.084] | Holm p = 1 | 558.55 | 26.67 |
| Geneformer-v2-ridge | k-shot | 8 | 0.840 [0.580, 1.119] | Holm p = 0.826645 | 693.59 | 40.23 |
| FS_LIN5_lam | k-shot | 9 | 0.848 [0.600, 1.132] | Holm p = 1 | 558.29 | 26.88 |
| SCimilarity-ridge | k-shot | 10 | 0.858 [0.556, 1.156] | Holm p = 0.226318 | 750.58 | 34.58 |
| scGPT-pancancer-ridge | k-shot | 11 | 0.865 [0.612, 1.163] | Holm p = 1 | 691.89 | 42.50 |
| Geneformer-104M-ridge | k-shot | 12 | 0.872 [0.622, 1.153] | Holm p = 1 | 686.70 | 44.47 |
| scGPT-human-ridge | k-shot | 13 | 0.912 [0.668, 1.161] | Holm p = 1 | 691.59 | 42.08 |
| GeneCompass-ridge | k-shot | 13 | 0.912 [0.671, 1.153] | Holm p = 1 | 692.88 | 40.02 |
| scPRINT-ridge | k-shot | 15 | 0.929 [0.698, 1.190] | Holm p = 0.382614 | 691.91 | 33.52 |
| NG-MC | k-shot | 15 | 0.929 [0.697, 1.187] | Holm p = 1 | 641.63 | 169.44 |
| Opal-v1-API-K562 | k-shot | 17 | 0.933 [0.571, 1.356] | Holm p = 1 | 1071.80 | 33.64 |
| AE-Linear | k-shot | 18 | 0.972 [0.742, 1.213] | Holm p = 0.122452 | 791.33 | 67.88 |
| ESM2-ridge | k-shot | 19 | 0.981 [0.751, 1.216] | Holm p = 0.330688 | 690.54 | 39.58 |
| NetProp | k-shot | 20 | 0.999 [0.998, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 1.038 [0.811, 1.277] | Holm p = 0.825439 | 803.91 | 37.48 |
| scGPT-PCA-ridge | k-shot | 22 | 1.041 [0.841, 1.243] | Holm p = 0.145569 | 666.01 | 42.83 |
| GenePT-ridge | k-shot | 23 | 1.042 [0.812, 1.278] | Holm p = 0.562958 | 714.34 | 39.86 |
| GenePert | k-shot | 24 | 1.281 [1.099, 1.502] | Holm p = 0.0595093 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 1.471 [1.093, 2.044] | Holm p = 0.61969 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.549 [1.220, 2.019] | Holm p = 0.703186 | 1211.15 | 255.48 |

#### Development, k = 5, unknown

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MID | k-shot | 1 | 0.856 [0.500, 1.309] |  | 558.13 | 27.03 |
| Opal-v1-API-K562 | k-shot | 2 | 0.863 [0.501, 1.318] | Holm p = 1 | 1071.80 | 33.64 |
| ADD | k-shot | 3 | 0.872 [0.477, 1.436] | Holm p = 1 | 557.59 | 26.77 |
| Singles-ridge | k-shot | 4 | 0.943 [0.589, 1.437] | Holm p = 1 | 559.36 | 25.59 |
| MIN | k-shot | 5 | 0.975 [0.620, 1.428] | Holm p = 1 | 558.55 | 26.67 |
| NetProp | k-shot | 6 | 0.999 [0.997, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| UCE-33L-ridge | k-shot | 7 | 1.001 [0.629, 1.519] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 8 | 1.012 [0.643, 1.522] | Holm p = 1 | 692.50 | 34.69 |
| FS_LIN5_lam | k-shot | 9 | 1.039 [0.657, 1.532] | Holm p = 1 | 558.29 | 26.88 |
| GeneCompass-ridge | k-shot | 10 | 1.055 [0.685, 1.571] | Holm p = 0.480743 | 692.88 | 40.02 |
| NG-MC | k-shot | 11 | 1.058 [0.651, 1.601] | Holm p = 0.826721 | 641.63 | 169.44 |
| Geneformer-v2-ridge | k-shot | 12 | 1.073 [0.690, 1.611] | Holm p = 0.359375 | 693.59 | 40.23 |
| scBIG-module-ridge | k-shot | 13 | 1.090 [0.690, 1.677] | Holm p = 0.00495911 | 632.45 | 25.75 |
| scGPT-human-ridge | k-shot | 14 | 1.118 [0.725, 1.662] | Holm p = 0.135818 | 691.59 | 42.08 |
| scGPT-pancancer-ridge | k-shot | 15 | 1.133 [0.735, 1.717] | Holm p = 0.248016 | 691.89 | 42.50 |
| Geneformer-104M-ridge | k-shot | 16 | 1.197 [0.758, 1.856] | Holm p = 0.0506287 | 686.70 | 44.47 |
| scPRINT-ridge | k-shot | 17 | 1.215 [0.794, 1.797] | Holm p = 0.0631714 | 691.91 | 33.52 |
| AE-Linear | k-shot | 18 | 1.254 [0.868, 1.808] | Holm p = 0.0478058 | 791.33 | 67.88 |
| ESM2-ridge | k-shot | 19 | 1.261 [0.810, 1.905] | Holm p = 0.0478058 | 690.54 | 39.58 |
| SCimilarity-ridge | k-shot | 20 | 1.273 [0.803, 1.918] | Holm p = 0.00921631 | 750.58 | 34.58 |
| scGPT-PCA-ridge | k-shot | 21 | 1.294 [0.876, 1.909] | Holm p = 0.0172729 | 666.01 | 42.83 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 1.325 [0.888, 1.980] | Holm p = 0.131378 | 803.91 | 37.48 |
| GenePT-ridge | k-shot | 23 | 1.377 [0.921, 2.016] | Holm p = 0.0478058 | 714.34 | 39.86 |
| GenePert | k-shot | 24 | 1.776 [1.210, 2.590] | Holm p = 0.00921631 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 1.908 [1.154, 3.102] | Holm p = 0.00495911 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 2.114 [1.429, 3.056] | Holm p = 0.0172729 | 1211.15 | 255.48 |

#### Development, k = 10, high

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MID | k-shot | 1 | 0.744 [0.517, 1.021] |  | 558.13 | 27.03 |
| MIN | k-shot | 2 | 0.751 [0.527, 1.022] | Holm p = 1 | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 3 | 0.765 [0.531, 1.057] | Holm p = 1 | 558.29 | 26.88 |
| ADD | k-shot | 4 | 0.772 [0.524, 1.073] | Holm p = 1 | 557.59 | 26.77 |
| Singles-ridge | k-shot | 4 | 0.772 [0.530, 1.068] | Holm p = 1 | 559.36 | 25.59 |
| UCE-33L-ridge | k-shot | 6 | 0.782 [0.548, 1.070] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 7 | 0.818 [0.575, 1.089] | Holm p = 1 | 692.50 | 34.69 |
| scBIG-module-ridge | k-shot | 8 | 0.819 [0.583, 1.109] | Holm p = 1 | 632.45 | 25.75 |
| Geneformer-v2-ridge | k-shot | 9 | 0.827 [0.582, 1.109] | Holm p = 1 | 693.59 | 40.23 |
| GeneCompass-ridge | k-shot | 10 | 0.834 [0.604, 1.108] | Holm p = 1 | 692.88 | 40.02 |
| scGPT-human-ridge | k-shot | 11 | 0.835 [0.610, 1.112] | Holm p = 1 | 691.59 | 42.08 |
| Geneformer-104M-ridge | k-shot | 12 | 0.853 [0.598, 1.159] | Holm p = 1 | 686.70 | 44.47 |
| scGPT-pancancer-ridge | k-shot | 13 | 0.880 [0.633, 1.154] | Holm p = 1 | 691.89 | 42.50 |
| scPRINT-ridge | k-shot | 14 | 0.888 [0.643, 1.197] | Holm p = 0.40451 | 691.91 | 33.52 |
| Opal-v1-API-K562 | k-shot | 15 | 0.906 [0.592, 1.308] | Holm p = 1 | 1071.80 | 33.64 |
| SCimilarity-ridge | k-shot | 16 | 0.907 [0.658, 1.205] | Holm p = 0.994095 | 750.58 | 34.58 |
| ESM2-ridge | k-shot | 17 | 0.936 [0.691, 1.222] | Holm p = 0.120804 | 690.54 | 39.58 |
| AE-Linear | k-shot | 18 | 0.974 [0.718, 1.290] | Holm p = 0.0186768 | 791.33 | 67.88 |
| CellGemma-A-token (embedding baseline) | k-shot | 19 | 0.984 [0.771, 1.268] | Holm p = 1 | 803.91 | 37.48 |
| NetProp | k-shot | 20 | 0.998 [0.996, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| GenePT-ridge | k-shot | 21 | 1.000 [0.739, 1.290] | Holm p = 0.0754852 | 714.34 | 39.86 |
| scGPT-PCA-ridge | k-shot | 22 | 1.017 [0.788, 1.301] | Holm p = 0.0975647 | 666.01 | 42.83 |
| NG-MC | k-shot | 23 | 1.033 [0.792, 1.327] | Holm p = 0.00964355 | 641.63 | 169.44 |
| GenePert | k-shot | 24 | 1.266 [0.990, 1.622] | Holm p = 0.00495911 | 2334.18 | 165.45 |
| GEARS-fitness | k-shot | 25 | 1.495 [1.184, 1.897] | Holm p = 0.0826263 | 1211.15 | 255.48 |
| DeKegel-RF | k-shot | 26 | 1.552 [1.094, 2.176] | Holm p = 1 | 705.08 | 236.80 |

#### Development, k = 10, low

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.691 [0.392, 1.072] |  | 557.59 | 26.77 |
| MID | k-shot | 1 | 0.691 [0.419, 1.044] | Holm p = 1 | 558.13 | 27.03 |
| MIN | k-shot | 3 | 0.708 [0.450, 1.048] | Holm p = 1 | 558.55 | 26.67 |
| Singles-ridge | k-shot | 4 | 0.717 [0.420, 1.095] | Holm p = 1 | 559.36 | 25.59 |
| GeneCompass-ridge | k-shot | 5 | 0.736 [0.443, 1.129] | Holm p = 1 | 692.88 | 40.02 |
| FS_LIN5_lam | k-shot | 6 | 0.741 [0.467, 1.097] | Holm p = 1 | 558.29 | 26.88 |
| UCE-33L-ridge | k-shot | 7 | 0.800 [0.464, 1.197] | Holm p = 0.606995 | 690.81 | 41.06 |
| SCimilarity-ridge | k-shot | 8 | 0.819 [0.482, 1.263] | Holm p = 1 | 750.58 | 34.58 |
| scBIG-module-ridge | k-shot | 9 | 0.829 [0.514, 1.261] | Holm p = 1 | 632.45 | 25.75 |
| NG-MC | k-shot | 10 | 0.831 [0.552, 1.173] | Holm p = 1 | 641.63 | 169.44 |
| scGPT-PCA-ridge | k-shot | 11 | 0.847 [0.540, 1.242] | Holm p = 1 | 666.01 | 42.83 |
| Geneformer-v2-ridge | k-shot | 12 | 0.866 [0.549, 1.252] | Holm p = 1 | 693.59 | 40.23 |
| scFoundation-ridge | k-shot | 13 | 0.870 [0.572, 1.232] | Holm p = 0.919464 | 692.50 | 34.69 |
| Geneformer-104M-ridge | k-shot | 14 | 0.878 [0.620, 1.243] | Holm p = 1 | 686.70 | 44.47 |
| scGPT-human-ridge | k-shot | 15 | 0.879 [0.625, 1.208] | Holm p = 1 | 691.59 | 42.08 |
| scGPT-pancancer-ridge | k-shot | 16 | 0.902 [0.564, 1.336] | Holm p = 1 | 691.89 | 42.50 |
| AE-Linear | k-shot | 17 | 0.905 [0.606, 1.343] | Holm p = 0.843048 | 791.33 | 67.88 |
| scPRINT-ridge | k-shot | 18 | 0.987 [0.711, 1.338] | Holm p = 0.0403748 | 691.91 | 33.52 |
| NetProp | k-shot | 19 | 0.998 [0.995, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| CellGemma-A-token (embedding baseline) | k-shot | 20 | 1.028 [0.780, 1.348] | Holm p = 0.95343 | 803.91 | 37.48 |
| Opal-v1-API-K562 | k-shot | 21 | 1.079 [0.551, 1.991] | Holm p = 1 | 1071.80 | 33.64 |
| ESM2-ridge | k-shot | 22 | 1.088 [0.748, 1.511] | Holm p = 0.00964355 | 690.54 | 39.58 |
| GenePT-ridge | k-shot | 23 | 1.097 [0.696, 1.603] | Holm p = 0.129547 | 714.34 | 39.86 |
| GenePert | k-shot | 24 | 1.284 [0.855, 1.915] | Holm p = 0.551147 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 1.734 [1.242, 2.473] | Holm p = 0.0316162 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.912 [1.318, 2.827] | Holm p = 0.00495911 | 1211.15 | 255.48 |

#### Development, k = 10, mid

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.630 [0.354, 0.925] |  | 557.59 | 26.77 |
| Singles-ridge | k-shot | 2 | 0.641 [0.378, 0.924] | Holm p = 1 | 559.36 | 25.59 |
| MID | k-shot | 3 | 0.644 [0.386, 0.907] | Holm p = 1 | 558.13 | 27.03 |
| UCE-33L-ridge | k-shot | 4 | 0.661 [0.398, 0.934] | Holm p = 1 | 690.81 | 41.06 |
| MIN | k-shot | 5 | 0.677 [0.445, 0.918] | Holm p = 1 | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 6 | 0.682 [0.449, 0.934] | Holm p = 1 | 558.29 | 26.88 |
| scFoundation-ridge | k-shot | 7 | 0.693 [0.439, 0.957] | Holm p = 1 | 692.50 | 34.69 |
| Geneformer-v2-ridge | k-shot | 8 | 0.703 [0.453, 0.953] | Holm p = 1 | 693.59 | 40.23 |
| scBIG-module-ridge | k-shot | 9 | 0.716 [0.471, 0.960] | Holm p = 1 | 632.45 | 25.75 |
| SCimilarity-ridge | k-shot | 10 | 0.759 [0.497, 1.004] | Holm p = 0.0391846 | 750.58 | 34.58 |
| Geneformer-104M-ridge | k-shot | 11 | 0.760 [0.551, 0.997] | Holm p = 1 | 686.70 | 44.47 |
| scGPT-pancancer-ridge | k-shot | 12 | 0.765 [0.531, 1.026] | Holm p = 1 | 691.89 | 42.50 |
| GeneCompass-ridge | k-shot | 13 | 0.780 [0.548, 0.991] | Holm p = 1 | 692.88 | 40.02 |
| scPRINT-ridge | k-shot | 14 | 0.789 [0.553, 1.043] | Holm p = 0.135406 | 691.91 | 33.52 |
| scGPT-human-ridge | k-shot | 14 | 0.789 [0.570, 1.001] | Holm p = 0.441559 | 691.59 | 42.08 |
| NG-MC | k-shot | 16 | 0.832 [0.622, 1.069] | Holm p = 1 | 641.63 | 169.44 |
| AE-Linear | k-shot | 16 | 0.832 [0.619, 1.045] | Holm p = 0.0628815 | 791.33 | 67.88 |
| Opal-v1-API-K562 | k-shot | 18 | 0.839 [0.467, 1.257] | Holm p = 1 | 1071.80 | 33.64 |
| ESM2-ridge | k-shot | 19 | 0.862 [0.638, 1.070] | Holm p = 0.100616 | 690.54 | 39.58 |
| GenePT-ridge | k-shot | 20 | 0.882 [0.647, 1.112] | Holm p = 0.620117 | 714.34 | 39.86 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.926 [0.745, 1.108] | Holm p = 0.367432 | 803.91 | 37.48 |
| scGPT-PCA-ridge | k-shot | 22 | 0.952 [0.793, 1.109] | Holm p = 0.109497 | 666.01 | 42.83 |
| NetProp | k-shot | 23 | 0.997 [0.992, 1.000] | Holm p = 1 | 567.59 | 73.19 |
| GenePert | k-shot | 24 | 1.121 [0.953, 1.328] | Holm p = 0.0247955 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 1.340 [1.016, 1.870] | Holm p = 0.511597 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.420 [1.140, 1.804] | Holm p = 0.327301 | 1211.15 | 255.48 |

#### Development, k = 10, unknown

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.706 [0.379, 1.137] |  | 557.59 | 26.77 |
| MID | k-shot | 2 | 0.718 [0.409, 1.127] | Holm p = 1 | 558.13 | 27.03 |
| Opal-v1-API-K562 | k-shot | 3 | 0.724 [0.411, 1.138] | Holm p = 1 | 1071.80 | 33.64 |
| Singles-ridge | k-shot | 4 | 0.730 [0.417, 1.144] | Holm p = 1 | 559.36 | 25.59 |
| MIN | k-shot | 5 | 0.772 [0.467, 1.179] | Holm p = 1 | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 6 | 0.780 [0.475, 1.181] | Holm p = 1 | 558.29 | 26.88 |
| UCE-33L-ridge | k-shot | 7 | 0.781 [0.461, 1.204] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 8 | 0.794 [0.471, 1.209] | Holm p = 1 | 692.50 | 34.69 |
| Geneformer-v2-ridge | k-shot | 9 | 0.857 [0.524, 1.289] | Holm p = 0.805359 | 693.59 | 40.23 |
| GeneCompass-ridge | k-shot | 9 | 0.857 [0.527, 1.290] | Holm p = 0.450836 | 692.88 | 40.02 |
| scBIG-module-ridge | k-shot | 11 | 0.878 [0.534, 1.364] | Holm p = 0.0350952 | 632.45 | 25.75 |
| NG-MC | k-shot | 12 | 0.893 [0.581, 1.313] | Holm p = 0.0623322 | 641.63 | 169.44 |
| scGPT-human-ridge | k-shot | 13 | 0.907 [0.586, 1.350] | Holm p = 0.170334 | 691.59 | 42.08 |
| scGPT-pancancer-ridge | k-shot | 14 | 0.930 [0.594, 1.387] | Holm p = 0.00495911 | 691.89 | 42.50 |
| Geneformer-104M-ridge | k-shot | 15 | 0.989 [0.637, 1.525] | Holm p = 0.025528 | 686.70 | 44.47 |
| scPRINT-ridge | k-shot | 16 | 0.996 [0.638, 1.501] | Holm p = 0.00952148 | 691.91 | 33.52 |
| NetProp | k-shot | 17 | 0.997 [0.993, 0.999] | Holm p = 1 | 567.59 | 73.19 |
| AE-Linear | k-shot | 18 | 1.032 [0.703, 1.482] | Holm p = 0.00495911 | 791.33 | 67.88 |
| ESM2-ridge | k-shot | 19 | 1.038 [0.652, 1.579] | Holm p = 0.00952148 | 690.54 | 39.58 |
| SCimilarity-ridge | k-shot | 20 | 1.047 [0.677, 1.585] | Holm p = 0.0159302 | 750.58 | 34.58 |
| scGPT-PCA-ridge | k-shot | 21 | 1.103 [0.760, 1.594] | Holm p = 0.00495911 | 666.01 | 42.83 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 1.113 [0.759, 1.603] | Holm p = 0.0410156 | 803.91 | 37.48 |
| GenePT-ridge | k-shot | 23 | 1.123 [0.727, 1.692] | Holm p = 0.025528 | 714.34 | 39.86 |
| GenePert | k-shot | 24 | 1.480 [0.993, 2.218] | Holm p = 0.00952148 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 1.684 [1.021, 2.801] | Holm p = 0.00952148 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.785 [1.187, 2.621] | Holm p = 0.0159302 | 1211.15 | 255.48 |

#### Development, k = 20, high

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MIN | k-shot | 1 | 0.618 [0.429, 0.855] |  | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 2 | 0.620 [0.433, 0.855] | Holm p = 1 | 558.29 | 26.88 |
| MID | k-shot | 3 | 0.630 [0.435, 0.877] | Holm p = 1 | 558.13 | 27.03 |
| ADD | k-shot | 4 | 0.651 [0.446, 0.911] | Holm p = 1 | 557.59 | 26.77 |
| Singles-ridge | k-shot | 5 | 0.652 [0.450, 0.908] | Holm p = 1 | 559.36 | 25.59 |
| UCE-33L-ridge | k-shot | 6 | 0.657 [0.460, 0.906] | Holm p = 1 | 690.81 | 41.06 |
| scBIG-module-ridge | k-shot | 7 | 0.680 [0.488, 0.928] | Holm p = 1 | 632.45 | 25.75 |
| Geneformer-v2-ridge | k-shot | 8 | 0.684 [0.487, 0.924] | Holm p = 1 | 693.59 | 40.23 |
| scFoundation-ridge | k-shot | 9 | 0.690 [0.494, 0.926] | Holm p = 1 | 692.50 | 34.69 |
| Geneformer-104M-ridge | k-shot | 10 | 0.697 [0.500, 0.940] | Holm p = 1 | 686.70 | 44.47 |
| scGPT-human-ridge | k-shot | 11 | 0.707 [0.505, 0.969] | Holm p = 1 | 691.59 | 42.08 |
| GeneCompass-ridge | k-shot | 12 | 0.716 [0.524, 0.951] | Holm p = 0.987061 | 692.88 | 40.02 |
| scGPT-pancancer-ridge | k-shot | 13 | 0.744 [0.543, 1.007] | Holm p = 1 | 691.89 | 42.50 |
| SCimilarity-ridge | k-shot | 14 | 0.758 [0.558, 1.015] | Holm p = 1 | 750.58 | 34.58 |
| scPRINT-ridge | k-shot | 15 | 0.767 [0.555, 1.048] | Holm p = 0.00946045 | 691.91 | 33.52 |
| Opal-v1-API-K562 | k-shot | 16 | 0.774 [0.502, 1.153] | Holm p = 1 | 1071.80 | 33.64 |
| ESM2-ridge | k-shot | 17 | 0.788 [0.581, 1.058] | Holm p = 0.0381775 | 690.54 | 39.58 |
| AE-Linear | k-shot | 18 | 0.815 [0.615, 1.062] | Holm p = 0.0305481 | 791.33 | 67.88 |
| CellGemma-A-token (embedding baseline) | k-shot | 19 | 0.823 [0.646, 1.077] | Holm p = 1 | 803.91 | 37.48 |
| scGPT-PCA-ridge | k-shot | 20 | 0.840 [0.650, 1.079] | Holm p = 0.0266418 | 666.01 | 42.83 |
| GenePT-ridge | k-shot | 21 | 0.856 [0.630, 1.130] | Holm p = 0.0345459 | 714.34 | 39.86 |
| NG-MC | k-shot | 22 | 0.899 [0.697, 1.175] | Holm p = 0.00946045 | 641.63 | 169.44 |
| NetProp | k-shot | 23 | 0.997 [0.993, 0.999] | Holm p = 1 | 567.59 | 73.19 |
| GenePert | k-shot | 24 | 1.065 [0.842, 1.376] | Holm p = 0.00495911 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 1.281 [0.899, 1.804] | Holm p = 1 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.286 [1.003, 1.662] | Holm p = 0.0523682 | 1211.15 | 255.48 |

#### Development, k = 20, low

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MID | k-shot | 1 | 0.584 [0.328, 0.952] |  | 558.13 | 27.03 |
| MIN | k-shot | 2 | 0.588 [0.340, 0.942] | Holm p = 1 | 558.55 | 26.67 |
| ADD | k-shot | 3 | 0.593 [0.327, 0.966] | Holm p = 1 | 557.59 | 26.77 |
| FS_LIN5_lam | k-shot | 4 | 0.601 [0.347, 0.962] | Holm p = 1 | 558.29 | 26.88 |
| Singles-ridge | k-shot | 5 | 0.602 [0.335, 0.981] | Holm p = 1 | 559.36 | 25.59 |
| GeneCompass-ridge | k-shot | 6 | 0.638 [0.376, 1.025] | Holm p = 1 | 692.88 | 40.02 |
| UCE-33L-ridge | k-shot | 7 | 0.678 [0.366, 1.089] | Holm p = 1 | 690.81 | 41.06 |
| SCimilarity-ridge | k-shot | 8 | 0.687 [0.384, 1.123] | Holm p = 1 | 750.58 | 34.58 |
| scBIG-module-ridge | k-shot | 9 | 0.705 [0.415, 1.128] | Holm p = 1 | 632.45 | 25.75 |
| scGPT-PCA-ridge | k-shot | 10 | 0.712 [0.431, 1.107] | Holm p = 1 | 666.01 | 42.83 |
| NG-MC | k-shot | 11 | 0.720 [0.474, 1.045] | Holm p = 0.476715 | 641.63 | 169.44 |
| Geneformer-v2-ridge | k-shot | 12 | 0.738 [0.454, 1.132] | Holm p = 1 | 693.59 | 40.23 |
| scFoundation-ridge | k-shot | 13 | 0.748 [0.470, 1.118] | Holm p = 0.669067 | 692.50 | 34.69 |
| scGPT-pancancer-ridge | k-shot | 14 | 0.749 [0.435, 1.184] | Holm p = 1 | 691.89 | 42.50 |
| scGPT-human-ridge | k-shot | 15 | 0.761 [0.538, 1.088] | Holm p = 1 | 691.59 | 42.08 |
| Geneformer-104M-ridge | k-shot | 16 | 0.762 [0.517, 1.141] | Holm p = 1 | 686.70 | 44.47 |
| AE-Linear | k-shot | 17 | 0.792 [0.518, 1.217] | Holm p = 0.398254 | 791.33 | 67.88 |
| scPRINT-ridge | k-shot | 18 | 0.878 [0.614, 1.231] | Holm p = 0.0506897 | 691.91 | 33.52 |
| CellGemma-A-token (embedding baseline) | k-shot | 19 | 0.900 [0.667, 1.220] | Holm p = 0.923386 | 803.91 | 37.48 |
| Opal-v1-API-K562 | k-shot | 20 | 0.911 [0.432, 1.752] | Holm p = 1 | 1071.80 | 33.64 |
| GenePT-ridge | k-shot | 21 | 0.945 [0.567, 1.459] | Holm p = 0.19162 | 714.34 | 39.86 |
| ESM2-ridge | k-shot | 22 | 0.953 [0.634, 1.387] | Holm p = 0.00979614 | 690.54 | 39.58 |
| NetProp | k-shot | 23 | 0.997 [0.993, 0.999] | Holm p = 1 | 567.59 | 73.19 |
| GenePert | k-shot | 24 | 1.151 [0.757, 1.781] | Holm p = 0.0663757 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 1.540 [1.062, 2.268] | Holm p = 0.00979614 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.682 [1.088, 2.652] | Holm p = 0.00979614 | 1211.15 | 255.48 |

#### Development, k = 20, mid

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MID | k-shot | 1 | 0.512 [0.268, 0.784] |  | 558.13 | 27.03 |
| ADD | k-shot | 2 | 0.518 [0.275, 0.792] | Holm p = 1 | 557.59 | 26.77 |
| Singles-ridge | k-shot | 3 | 0.521 [0.279, 0.790] | Holm p = 1 | 559.36 | 25.59 |
| MIN | k-shot | 4 | 0.525 [0.288, 0.783] | Holm p = 1 | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 5 | 0.526 [0.287, 0.787] | Holm p = 1 | 558.29 | 26.88 |
| UCE-33L-ridge | k-shot | 6 | 0.545 [0.313, 0.796] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 7 | 0.572 [0.345, 0.820] | Holm p = 1 | 692.50 | 34.69 |
| Geneformer-v2-ridge | k-shot | 8 | 0.582 [0.359, 0.811] | Holm p = 1 | 693.59 | 40.23 |
| scBIG-module-ridge | k-shot | 9 | 0.598 [0.385, 0.815] | Holm p = 1 | 632.45 | 25.75 |
| SCimilarity-ridge | k-shot | 10 | 0.625 [0.407, 0.848] | Holm p = 0.275513 | 750.58 | 34.58 |
| Geneformer-104M-ridge | k-shot | 11 | 0.633 [0.452, 0.836] | Holm p = 1 | 686.70 | 44.47 |
| scGPT-pancancer-ridge | k-shot | 12 | 0.641 [0.454, 0.856] | Holm p = 1 | 691.89 | 42.50 |
| GeneCompass-ridge | k-shot | 13 | 0.666 [0.463, 0.862] | Holm p = 0.0636749 | 692.88 | 40.02 |
| scGPT-human-ridge | k-shot | 14 | 0.674 [0.476, 0.875] | Holm p = 0.140015 | 691.59 | 42.08 |
| scPRINT-ridge | k-shot | 15 | 0.677 [0.461, 0.912] | Holm p = 0.0495911 | 691.91 | 33.52 |
| Opal-v1-API-K562 | k-shot | 16 | 0.690 [0.334, 1.128] | Holm p = 1 | 1071.80 | 33.64 |
| AE-Linear | k-shot | 17 | 0.702 [0.513, 0.897] | Holm p = 0.128601 | 791.33 | 67.88 |
| NG-MC | k-shot | 18 | 0.711 [0.527, 0.933] | Holm p = 1 | 641.63 | 169.44 |
| ESM2-ridge | k-shot | 19 | 0.735 [0.538, 0.937] | Holm p = 0.151489 | 690.54 | 39.58 |
| GenePT-ridge | k-shot | 20 | 0.751 [0.540, 0.976] | Holm p = 0.361038 | 714.34 | 39.86 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.788 [0.629, 0.951] | Holm p = 0.200378 | 803.91 | 37.48 |
| scGPT-PCA-ridge | k-shot | 22 | 0.793 [0.646, 0.946] | Holm p = 0.108093 | 666.01 | 42.83 |
| GenePert | k-shot | 23 | 0.954 [0.812, 1.137] | Holm p = 0.0958252 | 2334.18 | 165.45 |
| NetProp | k-shot | 24 | 0.996 [0.990, 1.000] | Holm p = 0.0681458 | 567.59 | 73.19 |
| DeKegel-RF | k-shot | 25 | 1.164 [0.864, 1.645] | Holm p = 0.186646 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.244 [0.974, 1.621] | Holm p = 0.206223 | 1211.15 | 255.48 |

#### Development, k = 20, unknown

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MID | k-shot | 1 | 0.534 [0.290, 0.846] |  | 558.13 | 27.03 |
| ADD | k-shot | 2 | 0.536 [0.287, 0.848] | Holm p = 1 | 557.59 | 26.77 |
| Opal-v1-API-K562 | k-shot | 3 | 0.542 [0.294, 0.860] | Holm p = 0.976562 | 1071.80 | 33.64 |
| Singles-ridge | k-shot | 4 | 0.545 [0.299, 0.856] | Holm p = 1 | 559.36 | 25.59 |
| MIN | k-shot | 5 | 0.548 [0.309, 0.851] | Holm p = 1 | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 6 | 0.556 [0.314, 0.861] | Holm p = 1 | 558.29 | 26.88 |
| UCE-33L-ridge | k-shot | 7 | 0.587 [0.333, 0.900] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 8 | 0.602 [0.342, 0.919] | Holm p = 0.506287 | 692.50 | 34.69 |
| Geneformer-v2-ridge | k-shot | 9 | 0.653 [0.399, 0.968] | Holm p = 0.672699 | 693.59 | 40.23 |
| GeneCompass-ridge | k-shot | 10 | 0.661 [0.414, 0.976] | Holm p = 0.0234985 | 692.88 | 40.02 |
| scBIG-module-ridge | k-shot | 11 | 0.684 [0.417, 1.038] | Holm p = 0.0114899 | 632.45 | 25.75 |
| NG-MC | k-shot | 12 | 0.694 [0.457, 1.011] | Holm p = 0.11087 | 641.63 | 169.44 |
| scGPT-human-ridge | k-shot | 13 | 0.703 [0.448, 1.032] | Holm p = 0.129959 | 691.59 | 42.08 |
| scGPT-pancancer-ridge | k-shot | 14 | 0.704 [0.449, 1.036] | Holm p = 0.0410156 | 691.89 | 42.50 |
| Geneformer-104M-ridge | k-shot | 15 | 0.765 [0.497, 1.136] | Holm p = 0.155731 | 686.70 | 44.47 |
| scPRINT-ridge | k-shot | 16 | 0.785 [0.497, 1.177] | Holm p = 0.00875854 | 691.91 | 33.52 |
| AE-Linear | k-shot | 17 | 0.802 [0.563, 1.133] | Holm p = 0.0285645 | 791.33 | 67.88 |
| ESM2-ridge | k-shot | 18 | 0.818 [0.514, 1.233] | Holm p = 0.00495911 | 690.54 | 39.58 |
| SCimilarity-ridge | k-shot | 18 | 0.818 [0.533, 1.214] | Holm p = 0.00875854 | 750.58 | 34.58 |
| scGPT-PCA-ridge | k-shot | 20 | 0.860 [0.592, 1.240] | Holm p = 0.00875854 | 666.01 | 42.83 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.875 [0.597, 1.258] | Holm p = 0.0311279 | 803.91 | 37.48 |
| GenePT-ridge | k-shot | 22 | 0.881 [0.578, 1.315] | Holm p = 0.0234985 | 714.34 | 39.86 |
| NetProp | k-shot | 23 | 0.994 [0.986, 0.999] | Holm p = 1 | 567.59 | 73.19 |
| GenePert | k-shot | 24 | 1.154 [0.775, 1.720] | Holm p = 0.00495911 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 1.366 [0.822, 2.274] | Holm p = 0.00495911 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.488 [0.968, 2.221] | Holm p = 0.00875854 | 1211.15 | 255.48 |

#### Development, k = 50, high

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| FS_LIN5_lam | k-shot | 1 | 0.561 [0.392, 0.784] |  | 558.29 | 26.88 |
| MIN | k-shot | 2 | 0.562 [0.392, 0.789] | Holm p = 1 | 558.55 | 26.67 |
| MID | k-shot | 3 | 0.563 [0.392, 0.792] | Holm p = 1 | 558.13 | 27.03 |
| Singles-ridge | k-shot | 4 | 0.564 [0.391, 0.798] | Holm p = 1 | 559.36 | 25.59 |
| ADD | k-shot | 4 | 0.564 [0.391, 0.800] | Holm p = 1 | 557.59 | 26.77 |
| UCE-33L-ridge | k-shot | 6 | 0.574 [0.403, 0.793] | Holm p = 1 | 690.81 | 41.06 |
| scBIG-module-ridge | k-shot | 7 | 0.599 [0.430, 0.824] | Holm p = 1 | 632.45 | 25.75 |
| scFoundation-ridge | k-shot | 8 | 0.602 [0.427, 0.819] | Holm p = 1 | 692.50 | 34.69 |
| Geneformer-v2-ridge | k-shot | 9 | 0.605 [0.433, 0.831] | Holm p = 1 | 693.59 | 40.23 |
| Geneformer-104M-ridge | k-shot | 10 | 0.610 [0.438, 0.844] | Holm p = 1 | 686.70 | 44.47 |
| scGPT-human-ridge | k-shot | 11 | 0.611 [0.443, 0.834] | Holm p = 1 | 691.59 | 42.08 |
| GeneCompass-ridge | k-shot | 12 | 0.617 [0.458, 0.821] | Holm p = 1 | 692.88 | 40.02 |
| SCimilarity-ridge | k-shot | 13 | 0.649 [0.477, 0.872] | Holm p = 1 | 750.58 | 34.58 |
| scGPT-pancancer-ridge | k-shot | 14 | 0.652 [0.480, 0.879] | Holm p = 1 | 691.89 | 42.50 |
| scPRINT-ridge | k-shot | 15 | 0.668 [0.493, 0.918] | Holm p = 0.211914 | 691.91 | 33.52 |
| ESM2-ridge | k-shot | 16 | 0.678 [0.509, 0.901] | Holm p = 0.117645 | 690.54 | 39.58 |
| AE-Linear | k-shot | 17 | 0.703 [0.515, 0.938] | Holm p = 0.0485077 | 791.33 | 67.88 |
| CellGemma-A-token (embedding baseline) | k-shot | 18 | 0.723 [0.562, 0.946] | Holm p = 1 | 803.91 | 37.48 |
| Opal-v1-API-K562 | k-shot | 19 | 0.725 [0.466, 1.082] | Holm p = 1 | 1071.80 | 33.64 |
| GenePT-ridge | k-shot | 20 | 0.732 [0.540, 0.969] | Holm p = 0.0785675 | 714.34 | 39.86 |
| scGPT-PCA-ridge | k-shot | 21 | 0.735 [0.565, 0.965] | Holm p = 0.00964355 | 666.01 | 42.83 |
| NG-MC | k-shot | 22 | 0.846 [0.654, 1.090] | Holm p = 0.00495911 | 641.63 | 169.44 |
| GenePert | k-shot | 23 | 0.953 [0.749, 1.233] | Holm p = 0.00495911 | 2334.18 | 165.45 |
| NetProp | k-shot | 24 | 0.991 [0.979, 0.998] | Holm p = 0.709717 | 567.59 | 73.19 |
| DeKegel-RF | k-shot | 25 | 1.154 [0.799, 1.645] | Holm p = 1 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.160 [0.902, 1.500] | Holm p = 0.0629425 | 1211.15 | 255.48 |

#### Development, k = 50, low

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.486 [0.258, 0.802] |  | 557.59 | 26.77 |
| Singles-ridge | k-shot | 2 | 0.490 [0.261, 0.808] | Holm p = 1 | 559.36 | 25.59 |
| MID | k-shot | 2 | 0.490 [0.265, 0.801] | Holm p = 1 | 558.13 | 27.03 |
| MIN | k-shot | 4 | 0.497 [0.275, 0.800] | Holm p = 1 | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 5 | 0.501 [0.277, 0.807] | Holm p = 1 | 558.29 | 26.88 |
| GeneCompass-ridge | k-shot | 6 | 0.528 [0.320, 0.831] | Holm p = 1 | 692.88 | 40.02 |
| UCE-33L-ridge | k-shot | 7 | 0.556 [0.293, 0.915] | Holm p = 0.168549 | 690.81 | 41.06 |
| SCimilarity-ridge | k-shot | 8 | 0.574 [0.324, 0.932] | Holm p = 1 | 750.58 | 34.58 |
| scGPT-PCA-ridge | k-shot | 9 | 0.581 [0.361, 0.905] | Holm p = 1 | 666.01 | 42.83 |
| scBIG-module-ridge | k-shot | 10 | 0.594 [0.358, 0.932] | Holm p = 1 | 632.45 | 25.75 |
| Geneformer-v2-ridge | k-shot | 11 | 0.621 [0.383, 0.961] | Holm p = 1 | 693.59 | 40.23 |
| scGPT-pancancer-ridge | k-shot | 12 | 0.622 [0.359, 1.012] | Holm p = 1 | 691.89 | 42.50 |
| Geneformer-104M-ridge | k-shot | 13 | 0.623 [0.413, 0.942] | Holm p = 1 | 686.70 | 44.47 |
| scFoundation-ridge | k-shot | 14 | 0.624 [0.391, 0.948] | Holm p = 0.25589 | 692.50 | 34.69 |
| scGPT-human-ridge | k-shot | 15 | 0.634 [0.440, 0.905] | Holm p = 1 | 691.59 | 42.08 |
| AE-Linear | k-shot | 16 | 0.646 [0.409, 1.021] | Holm p = 1 | 791.33 | 67.88 |
| NG-MC | k-shot | 17 | 0.654 [0.436, 0.928] | Holm p = 1 | 641.63 | 169.44 |
| scPRINT-ridge | k-shot | 18 | 0.711 [0.475, 1.021] | Holm p = 0.0138245 | 691.91 | 33.52 |
| CellGemma-A-token (embedding baseline) | k-shot | 19 | 0.748 [0.548, 1.013] | Holm p = 1 | 803.91 | 37.48 |
| ESM2-ridge | k-shot | 20 | 0.790 [0.521, 1.160] | Holm p = 0.00495911 | 690.54 | 39.58 |
| GenePT-ridge | k-shot | 21 | 0.795 [0.467, 1.285] | Holm p = 0.0766296 | 714.34 | 39.86 |
| Opal-v1-API-K562 | k-shot | 22 | 0.874 [0.393, 1.803] | Holm p = 1 | 1071.80 | 33.64 |
| GenePert | k-shot | 23 | 0.972 [0.628, 1.562] | Holm p = 0.124054 | 2334.18 | 165.45 |
| NetProp | k-shot | 24 | 0.991 [0.981, 0.997] | Holm p = 1 | 567.59 | 73.19 |
| DeKegel-RF | k-shot | 25 | 1.337 [0.898, 2.014] | Holm p = 0.0138245 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.427 [0.924, 2.297] | Holm p = 0.00495911 | 1211.15 | 255.48 |

#### Development, k = 50, mid

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| Singles-ridge | k-shot | 1 | 0.452 [0.238, 0.687] |  | 559.36 | 25.59 |
| ADD | k-shot | 2 | 0.453 [0.238, 0.687] | Holm p = 1 | 557.59 | 26.77 |
| MID | k-shot | 2 | 0.453 [0.237, 0.689] | Holm p = 1 | 558.13 | 27.03 |
| MIN | k-shot | 4 | 0.457 [0.239, 0.694] | Holm p = 1 | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 5 | 0.458 [0.240, 0.694] | Holm p = 1 | 558.29 | 26.88 |
| UCE-33L-ridge | k-shot | 6 | 0.476 [0.271, 0.694] | Holm p = 1 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 7 | 0.502 [0.307, 0.706] | Holm p = 1 | 692.50 | 34.69 |
| Geneformer-v2-ridge | k-shot | 8 | 0.503 [0.304, 0.705] | Holm p = 1 | 693.59 | 40.23 |
| scBIG-module-ridge | k-shot | 9 | 0.531 [0.349, 0.718] | Holm p = 1 | 632.45 | 25.75 |
| SCimilarity-ridge | k-shot | 10 | 0.540 [0.339, 0.745] | Holm p = 0.216705 | 750.58 | 34.58 |
| Geneformer-104M-ridge | k-shot | 11 | 0.550 [0.379, 0.735] | Holm p = 1 | 686.70 | 44.47 |
| scGPT-pancancer-ridge | k-shot | 12 | 0.569 [0.405, 0.764] | Holm p = 1 | 691.89 | 42.50 |
| GeneCompass-ridge | k-shot | 13 | 0.573 [0.399, 0.752] | Holm p = 1 | 692.88 | 40.02 |
| scPRINT-ridge | k-shot | 14 | 0.588 [0.405, 0.794] | Holm p = 0.142578 | 691.91 | 33.52 |
| scGPT-human-ridge | k-shot | 14 | 0.588 [0.420, 0.764] | Holm p = 0.698547 | 691.59 | 42.08 |
| AE-Linear | k-shot | 16 | 0.612 [0.441, 0.794] | Holm p = 0.115204 | 791.33 | 67.88 |
| ESM2-ridge | k-shot | 17 | 0.628 [0.458, 0.804] | Holm p = 0.484589 | 690.54 | 39.58 |
| GenePT-ridge | k-shot | 18 | 0.644 [0.457, 0.848] | Holm p = 0.886414 | 714.34 | 39.86 |
| Opal-v1-API-K562 | k-shot | 19 | 0.645 [0.313, 1.056] | Holm p = 1 | 1071.80 | 33.64 |
| NG-MC | k-shot | 20 | 0.660 [0.485, 0.874] | Holm p = 1 | 641.63 | 169.44 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.694 [0.541, 0.851] | Holm p = 0.281158 | 803.91 | 37.48 |
| scGPT-PCA-ridge | k-shot | 22 | 0.696 [0.556, 0.851] | Holm p = 0.107391 | 666.01 | 42.83 |
| GenePert | k-shot | 23 | 0.842 [0.694, 1.031] | Holm p = 0.0856934 | 2334.18 | 165.45 |
| NetProp | k-shot | 24 | 0.990 [0.977, 0.999] | Holm p = 0.0098877 | 567.59 | 73.19 |
| DeKegel-RF | k-shot | 25 | 1.030 [0.767, 1.475] | Holm p = 0.201874 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.115 [0.886, 1.438] | Holm p = 0.156006 | 1211.15 | 255.48 |

#### Development, k = 50, unknown

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.456 [0.244, 0.726] |  | 557.59 | 26.77 |
| Singles-ridge | k-shot | 2 | 0.458 [0.247, 0.729] | Holm p = 1 | 559.36 | 25.59 |
| MID | k-shot | 3 | 0.459 [0.247, 0.731] | Holm p = 1 | 558.13 | 27.03 |
| MIN | k-shot | 4 | 0.465 [0.253, 0.735] | Holm p = 1 | 558.55 | 26.67 |
| FS_LIN5_lam | k-shot | 5 | 0.467 [0.256, 0.736] | Holm p = 1 | 558.29 | 26.88 |
| Opal-v1-API-K562 | k-shot | 6 | 0.469 [0.252, 0.760] | Holm p = 1 | 1071.80 | 33.64 |
| UCE-33L-ridge | k-shot | 7 | 0.494 [0.276, 0.766] | Holm p = 0.127106 | 690.81 | 41.06 |
| scFoundation-ridge | k-shot | 8 | 0.510 [0.286, 0.788] | Holm p = 0.030365 | 692.50 | 34.69 |
| Geneformer-v2-ridge | k-shot | 9 | 0.553 [0.331, 0.818] | Holm p = 0.336914 | 693.59 | 40.23 |
| GeneCompass-ridge | k-shot | 10 | 0.560 [0.348, 0.831] | Holm p = 0.00875854 | 692.88 | 40.02 |
| scBIG-module-ridge | k-shot | 11 | 0.579 [0.351, 0.886] | Holm p = 0.0106201 | 632.45 | 25.75 |
| scGPT-human-ridge | k-shot | 12 | 0.596 [0.373, 0.874] | Holm p = 0.272141 | 691.59 | 42.08 |
| NG-MC | k-shot | 13 | 0.597 [0.391, 0.881] | Holm p = 0.204926 | 641.63 | 169.44 |
| scGPT-pancancer-ridge | k-shot | 14 | 0.605 [0.380, 0.892] | Holm p = 0.0530548 | 691.89 | 42.50 |
| Geneformer-104M-ridge | k-shot | 15 | 0.664 [0.424, 1.005] | Holm p = 0.195282 | 686.70 | 44.47 |
| scPRINT-ridge | k-shot | 16 | 0.674 [0.424, 1.013] | Holm p = 0.00495911 | 691.91 | 33.52 |
| ESM2-ridge | k-shot | 17 | 0.683 [0.423, 1.028] | Holm p = 0.00495911 | 690.54 | 39.58 |
| AE-Linear | k-shot | 18 | 0.686 [0.480, 0.968] | Holm p = 0.0492859 | 791.33 | 67.88 |
| SCimilarity-ridge | k-shot | 19 | 0.702 [0.450, 1.048] | Holm p = 0.00875854 | 750.58 | 34.58 |
| scGPT-PCA-ridge | k-shot | 20 | 0.733 [0.504, 1.046] | Holm p = 0.00875854 | 666.01 | 42.83 |
| GenePT-ridge | k-shot | 21 | 0.742 [0.485, 1.103] | Holm p = 0.0195007 | 714.34 | 39.86 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 0.748 [0.508, 1.082] | Holm p = 0.00495911 | 803.91 | 37.48 |
| NetProp | k-shot | 23 | 0.987 [0.971, 0.998] | Holm p = 0.20813 | 567.59 | 73.19 |
| GenePert | k-shot | 24 | 1.015 [0.674, 1.538] | Holm p = 0.00495911 | 2334.18 | 165.45 |
| DeKegel-RF | k-shot | 25 | 1.206 [0.705, 2.058] | Holm p = 0.00875854 | 705.08 | 236.80 |
| GEARS-fitness | k-shot | 26 | 1.285 [0.827, 1.946] | Holm p = 0.00875854 | 1211.15 | 255.48 |

#### Retrospective SHEN26, k = 0, high

1 labs, 2 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| CellGemma-A-token (embedding baseline) | 1 | 0.939 [0.865, 1.020] |  | 560.18 | 3.34 |
| Singles-ridge | 2 | 0.955 [0.868, 1.051] | Holm p = 1 | 295.15 | 1.42 |
| scBIG-module-ridge | 3 | 0.973 [0.876, 1.082] | Holm p = 1 | 369.09 | 2.70 |
| ESM2-ridge | 4 | 0.997 [0.943, 1.054] | Holm p = 1 | 410.77 | 1.91 |
| MID | 5 | 1.000 [1.000, 1.000] | Holm p = 1 | 260.62 | 1.33 |
| NetProp | 5 | 1.000 [1.000, 1.000] | Holm p = 1 | 271.36 | 10.72 |
| Opal-v1-API-K562 | 5 | 1.000 [1.000, 1.000] | Holm p = 1 | 719.59 | 2.55 |
| scPRINT-ridge | 8 | 1.022 [0.994, 1.050] | Holm p = 1 | 414.61 | 2.23 |
| scGPT-human-ridge | 9 | 1.024 [1.011, 1.037] | Holm p = 1 | 414.30 | 2.41 |
| scGPT-pancancer-ridge | 10 | 1.027 [1.021, 1.033] | Holm p = 1 | 413.54 | 2.47 |
| ADD | 11 | 1.028 [0.922, 1.145] | Holm p = 1 | 258.21 | 1.38 |
| GEARS-fitness | 12 | 1.043 [1.010, 1.076] | Holm p = 1 | 835.38 | 18.81 |
| SCimilarity-ridge | 13 | 1.048 [0.907, 1.212] | Holm p = 1 | 505.31 | 2.41 |
| Geneformer-v2-ridge | 14 | 1.067 [1.063, 1.071] | Holm p = 1 | 415.00 | 2.58 |
| Geneformer-104M-ridge | 15 | 1.074 [0.901, 1.281] | Holm p = 1 | 436.43 | 2.72 |
| GeneCompass-ridge | 16 | 1.075 [1.071, 1.079] | Holm p = 1 | 413.49 | 2.48 |
| AE-Linear | 17 | 1.100 [0.938, 1.290] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | 18 | 1.103 [1.053, 1.156] | Holm p = 1 | 425.59 | 1.92 |
| NG-MC | 19 | 1.104 [0.976, 1.248] | Holm p = 1 | 412.61 | 6.92 |
| scFoundation-ridge | 20 | 1.109 [1.106, 1.112] | Holm p = 1 | 415.68 | 2.34 |
| UCE-33L-ridge | 21 | 1.111 [1.094, 1.128] | Holm p = 1 | 415.40 | 2.58 |
| scGPT-PCA-ridge | 22 | 1.136 [0.951, 1.357] | Holm p = 1 | 398.89 | 2.55 |
| DeKegel-RF | 23 | 1.270 [1.024, 1.575] | Holm p = 1 | 402.19 | 8.39 |
| MIN | 24 | 1.381 [1.334, 1.429] | Holm p = 1 | 258.65 | 1.39 |
| GenePert | 25 | 1.446 [1.176, 1.779] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 0, low

1 labs, 2 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| GeneCompass-ridge | 1 | 0.972 [0.945, 0.999] |  | 413.49 | 2.48 |
| scPRINT-ridge | 2 | 0.973 [0.948, 0.998] | Holm p = 1 | 414.61 | 2.23 |
| Geneformer-v2-ridge | 3 | 0.985 [0.969, 1.002] | Holm p = 1 | 415.00 | 2.58 |
| CellGemma-A-token (embedding baseline) | 4 | 1.000 [0.943, 1.060] | Holm p = 1 | 560.18 | 3.34 |
| MID | 4 | 1.000 [1.000, 1.000] | Holm p = 1 | 260.62 | 1.33 |
| NetProp | 4 | 1.000 [1.000, 1.000] | Holm p = 1 | 271.36 | 10.72 |
| Opal-v1-API-K562 | 4 | 1.000 [1.000, 1.000] | Holm p = 1 | 719.59 | 2.55 |
| UCE-33L-ridge | 8 | 1.002 [0.997, 1.007] | Holm p = 1 | 415.40 | 2.58 |
| scFoundation-ridge | 9 | 1.009 [1.005, 1.013] | Holm p = 1 | 415.68 | 2.34 |
| scGPT-human-ridge | 10 | 1.014 [0.992, 1.037] | Holm p = 1 | 414.30 | 2.41 |
| ESM2-ridge | 11 | 1.023 [0.946, 1.106] | Holm p = 1 | 410.77 | 1.91 |
| scGPT-pancancer-ridge | 12 | 1.077 [1.040, 1.116] | Holm p = 1 | 413.54 | 2.47 |
| GenePT-ridge | 13 | 1.171 [1.099, 1.247] | Holm p = 1 | 425.59 | 1.92 |
| scBIG-module-ridge | 14 | 1.191 [1.087, 1.305] | Holm p = 1 | 369.09 | 2.70 |
| Singles-ridge | 15 | 1.198 [1.072, 1.340] | Holm p = 1 | 295.15 | 1.42 |
| ADD | 16 | 1.205 [1.140, 1.274] | Holm p = 1 | 258.21 | 1.38 |
| NG-MC | 16 | 1.205 [1.137, 1.277] | Holm p = 1 | 412.61 | 6.92 |
| GEARS-fitness | 18 | 1.228 [1.182, 1.276] | Holm p = 1 | 835.38 | 18.81 |
| MIN | 19 | 1.278 [1.127, 1.450] | Holm p = 1 | 258.65 | 1.39 |
| Geneformer-104M-ridge | 20 | 1.293 [1.236, 1.353] | Holm p = 1 | 436.43 | 2.72 |
| AE-Linear | 21 | 1.336 [1.276, 1.399] | Holm p = 1 | 542.74 | 3.41 |
| scGPT-PCA-ridge | 22 | 1.350 [1.266, 1.439] | Holm p = 1 | 398.89 | 2.55 |
| SCimilarity-ridge | 23 | 1.404 [1.337, 1.473] | Holm p = 1 | 505.31 | 2.41 |
| DeKegel-RF | 24 | 1.579 [1.497, 1.665] | Holm p = 1 | 402.19 | 8.39 |
| GenePert | 25 | 1.884 [1.817, 1.954] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 0, mid

1 labs, 2 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| GEARS-fitness | 1 | 0.935 [0.893, 0.979] |  | 835.38 | 18.81 |
| Singles-ridge | 2 | 0.945 [0.917, 0.974] | Holm p = 1 | 295.15 | 1.42 |
| scBIG-module-ridge | 3 | 0.949 [0.912, 0.986] | Holm p = 1 | 369.09 | 2.70 |
| scPRINT-ridge | 4 | 0.973 [0.949, 0.998] | Holm p = 1 | 414.61 | 2.23 |
| Geneformer-v2-ridge | 5 | 0.984 [0.950, 1.020] | Holm p = 1 | 415.00 | 2.58 |
| scGPT-pancancer-ridge | 6 | 0.991 [0.961, 1.023] | Holm p = 1 | 413.54 | 2.47 |
| GeneCompass-ridge | 7 | 0.992 [0.956, 1.030] | Holm p = 1 | 413.49 | 2.48 |
| MID | 8 | 1.000 [1.000, 1.000] | Holm p = 1 | 260.62 | 1.33 |
| NetProp | 8 | 1.000 [1.000, 1.000] | Holm p = 1 | 271.36 | 10.72 |
| Opal-v1-API-K562 | 8 | 1.000 [1.000, 1.000] | Holm p = 1 | 719.59 | 2.55 |
| UCE-33L-ridge | 11 | 1.001 [0.958, 1.046] | Holm p = 1 | 415.40 | 2.58 |
| ADD | 12 | 1.011 [0.932, 1.096] | Holm p = 1 | 258.21 | 1.38 |
| NG-MC | 12 | 1.011 [0.934, 1.095] | Holm p = 1 | 412.61 | 6.92 |
| scFoundation-ridge | 14 | 1.015 [0.981, 1.049] | Holm p = 1 | 415.68 | 2.34 |
| ESM2-ridge | 15 | 1.020 [0.989, 1.051] | Holm p = 1 | 410.77 | 1.91 |
| CellGemma-A-token (embedding baseline) | 16 | 1.021 [0.992, 1.051] | Holm p = 1 | 560.18 | 3.34 |
| scGPT-human-ridge | 17 | 1.025 [1.003, 1.046] | Holm p = 1 | 414.30 | 2.41 |
| GenePT-ridge | 18 | 1.032 [1.009, 1.055] | Holm p = 1 | 425.59 | 1.92 |
| Geneformer-104M-ridge | 19 | 1.037 [0.914, 1.176] | Holm p = 1 | 436.43 | 2.72 |
| DeKegel-RF | 20 | 1.081 [0.909, 1.286] | Holm p = 1 | 402.19 | 8.39 |
| SCimilarity-ridge | 21 | 1.087 [0.988, 1.195] | Holm p = 1 | 505.31 | 2.41 |
| scGPT-PCA-ridge | 22 | 1.093 [0.970, 1.231] | Holm p = 1 | 398.89 | 2.55 |
| AE-Linear | 23 | 1.114 [1.038, 1.196] | Holm p = 1 | 542.74 | 3.41 |
| MIN | 24 | 1.254 [1.251, 1.257] | Holm p = 1 | 258.65 | 1.39 |
| GenePert | 25 | 1.326 [1.191, 1.476] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 0, unknown

1 labs, 2 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MID | 1 | 1.000 [1.000, 1.000] |  | 260.62 | 1.33 |
| NetProp | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 271.36 | 10.72 |
| Opal-v1-API-K562 | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 719.59 | 2.55 |
| scGPT-pancancer-ridge | 4 | 1.069 [0.992, 1.150] | Holm p = 1 | 413.54 | 2.47 |
| UCE-33L-ridge | 5 | 1.091 [1.016, 1.171] | Holm p = 1 | 415.40 | 2.58 |
| scFoundation-ridge | 6 | 1.102 [1.012, 1.200] | Holm p = 1 | 415.68 | 2.34 |
| scPRINT-ridge | 7 | 1.107 [1.010, 1.212] | Holm p = 1 | 414.61 | 2.23 |
| Geneformer-v2-ridge | 7 | 1.107 [1.016, 1.206] | Holm p = 1 | 415.00 | 2.58 |
| ESM2-ridge | 7 | 1.107 [0.976, 1.257] | Holm p = 1 | 410.77 | 1.91 |
| GeneCompass-ridge | 10 | 1.123 [1.067, 1.181] | Holm p = 1 | 413.49 | 2.48 |
| scGPT-human-ridge | 11 | 1.144 [1.070, 1.223] | Holm p = 1 | 414.30 | 2.41 |
| CellGemma-A-token (embedding baseline) | 12 | 1.195 [1.189, 1.201] | Holm p = 1 | 560.18 | 3.34 |
| Singles-ridge | 13 | 1.246 [1.175, 1.321] | Holm p = 1 | 295.15 | 1.42 |
| MIN | 14 | 1.269 [1.206, 1.335] | Holm p = 1 | 258.65 | 1.39 |
| ADD | 15 | 1.273 [1.253, 1.293] | Holm p = 1 | 258.21 | 1.38 |
| NG-MC | 16 | 1.276 [1.258, 1.294] | Holm p = 1 | 412.61 | 6.92 |
| scBIG-module-ridge | 17 | 1.293 [1.220, 1.371] | Holm p = 1 | 369.09 | 2.70 |
| GenePT-ridge | 18 | 1.320 [1.247, 1.398] | Holm p = 1 | 425.59 | 1.92 |
| Geneformer-104M-ridge | 19 | 1.365 [1.357, 1.372] | Holm p = 1 | 436.43 | 2.72 |
| SCimilarity-ridge | 20 | 1.407 [1.397, 1.417] | Holm p = 1 | 505.31 | 2.41 |
| scGPT-PCA-ridge | 21 | 1.418 [1.370, 1.468] | Holm p = 1 | 398.89 | 2.55 |
| AE-Linear | 22 | 1.425 [1.368, 1.484] | Holm p = 1 | 542.74 | 3.41 |
| GEARS-fitness | 23 | 1.460 [1.390, 1.533] | Holm p = 1 | 835.38 | 18.81 |
| GenePert | 24 | 1.943 [1.857, 2.032] | Holm p = 1 | 795.48 | 233.98 |
| DeKegel-RF | 25 | 1.952 [1.876, 2.031] | Holm p = 1 | 402.19 | 8.39 |

#### Retrospective SHEN26, k = 5, high

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 271.36 | 10.72 |
| MID | k-shot | 2 | 1.219 [1.142, 1.302] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 2 | 1.219 [1.142, 1.302] | Holm p = 1 | 719.59 | 2.55 |
| ADD | k-shot | 4 | 1.236 [1.175, 1.301] | Holm p = 1 | 258.21 | 1.38 |
| CellGemma-A-token (embedding baseline) | k-shot | 5 | 1.237 [1.213, 1.261] | Holm p = 1 | 560.18 | 3.34 |
| MIN | k-shot | 6 | 1.244 [1.144, 1.354] | Holm p = 1 | 258.65 | 1.39 |
| Geneformer-104M-ridge | k-shot | 7 | 1.246 [1.236, 1.257] | Holm p = 1 | 436.43 | 2.72 |
| SCimilarity-ridge | k-shot | 8 | 1.252 [1.220, 1.285] | Holm p = 1 | 505.31 | 2.41 |
| Singles-ridge | k-shot | 9 | 1.272 [1.195, 1.353] | Holm p = 1 | 295.15 | 1.42 |
| scBIG-module-ridge | k-shot | 10 | 1.274 [1.224, 1.326] | Holm p = 1 | 369.09 | 2.70 |
| scGPT-pancancer-ridge | k-shot | 11 | 1.278 [1.202, 1.359] | Holm p = 1 | 413.54 | 2.47 |
| scGPT-human-ridge | k-shot | 12 | 1.280 [1.216, 1.348] | Holm p = 1 | 414.30 | 2.41 |
| Geneformer-v2-ridge | k-shot | 13 | 1.281 [1.203, 1.364] | Holm p = 1 | 415.00 | 2.58 |
| scFoundation-ridge | k-shot | 14 | 1.288 [1.213, 1.368] | Holm p = 1 | 415.68 | 2.34 |
| UCE-33L-ridge | k-shot | 15 | 1.294 [1.198, 1.397] | Holm p = 1 | 415.40 | 2.58 |
| GeneCompass-ridge | k-shot | 16 | 1.296 [1.224, 1.373] | Holm p = 1 | 413.49 | 2.48 |
| scGPT-PCA-ridge | k-shot | 17 | 1.303 [1.294, 1.311] | Holm p = 1 | 398.89 | 2.55 |
| NG-MC | k-shot | 18 | 1.330 [1.291, 1.370] | Holm p = 1 | 412.61 | 6.92 |
| DeKegel-RF | k-shot | 19 | 1.331 [1.329, 1.332] | Holm p = 1 | 402.19 | 8.39 |
| scPRINT-ridge | k-shot | 20 | 1.335 [1.263, 1.412] | Holm p = 1 | 414.61 | 2.23 |
| AE-Linear | k-shot | 21 | 1.338 [1.319, 1.357] | Holm p = 1 | 542.74 | 3.41 |
| FS_LIN5_lam | k-shot | 22 | 1.347 [1.216, 1.492] | Holm p = 1 | 258.07 | 1.31 |
| ESM2-ridge | k-shot | 23 | 1.361 [1.312, 1.413] | Holm p = 1 | 410.77 | 1.91 |
| GenePT-ridge | k-shot | 24 | 1.476 [1.410, 1.545] | Holm p = 1 | 425.59 | 1.92 |
| GEARS-fitness | k-shot | 25 | 1.480 [1.448, 1.513] | Holm p = 1 | 835.38 | 18.81 |
| GenePert | k-shot | 26 | 1.625 [1.587, 1.664] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 5, low

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 271.36 | 10.72 |
| scBIG-module-ridge | k-shot | 2 | 1.231 [1.156, 1.312] | Holm p = 1 | 369.09 | 2.70 |
| MID | k-shot | 3 | 1.243 [1.153, 1.340] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 3 | 1.243 [1.153, 1.340] | Holm p = 1 | 719.59 | 2.55 |
| GeneCompass-ridge | k-shot | 5 | 1.255 [1.150, 1.370] | Holm p = 1 | 413.49 | 2.48 |
| MIN | k-shot | 6 | 1.256 [1.175, 1.344] | Holm p = 1 | 258.65 | 1.39 |
| CellGemma-A-token (embedding baseline) | k-shot | 7 | 1.258 [1.187, 1.332] | Holm p = 1 | 560.18 | 3.34 |
| Singles-ridge | k-shot | 7 | 1.258 [1.159, 1.366] | Holm p = 1 | 295.15 | 1.42 |
| FS_LIN5_lam | k-shot | 9 | 1.264 [1.166, 1.370] | Holm p = 1 | 258.07 | 1.31 |
| UCE-33L-ridge | k-shot | 10 | 1.268 [1.158, 1.389] | Holm p = 1 | 415.40 | 2.58 |
| scFoundation-ridge | k-shot | 11 | 1.271 [1.175, 1.376] | Holm p = 1 | 415.68 | 2.34 |
| Geneformer-v2-ridge | k-shot | 12 | 1.273 [1.165, 1.391] | Holm p = 1 | 415.00 | 2.58 |
| ADD | k-shot | 13 | 1.274 [1.170, 1.387] | Holm p = 1 | 258.21 | 1.38 |
| NG-MC | k-shot | 14 | 1.275 [1.164, 1.397] | Holm p = 1 | 412.61 | 6.92 |
| scPRINT-ridge | k-shot | 15 | 1.285 [1.185, 1.392] | Holm p = 1 | 414.61 | 2.23 |
| scGPT-human-ridge | k-shot | 16 | 1.316 [1.203, 1.440] | Holm p = 1 | 414.30 | 2.41 |
| scGPT-PCA-ridge | k-shot | 17 | 1.329 [1.233, 1.434] | Holm p = 1 | 398.89 | 2.55 |
| Geneformer-104M-ridge | k-shot | 18 | 1.330 [1.221, 1.448] | Holm p = 1 | 436.43 | 2.72 |
| ESM2-ridge | k-shot | 19 | 1.331 [1.222, 1.450] | Holm p = 1 | 410.77 | 1.91 |
| DeKegel-RF | k-shot | 20 | 1.338 [1.266, 1.415] | Holm p = 1 | 402.19 | 8.39 |
| scGPT-pancancer-ridge | k-shot | 21 | 1.371 [1.251, 1.503] | Holm p = 1 | 413.54 | 2.47 |
| SCimilarity-ridge | k-shot | 22 | 1.437 [1.354, 1.525] | Holm p = 1 | 505.31 | 2.41 |
| AE-Linear | k-shot | 23 | 1.457 [1.329, 1.598] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 24 | 1.478 [1.376, 1.588] | Holm p = 1 | 425.59 | 1.92 |
| GEARS-fitness | k-shot | 25 | 1.747 [1.646, 1.855] | Holm p = 1 | 835.38 | 18.81 |
| GenePert | k-shot | 26 | 1.899 [1.755, 2.055] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 5, mid

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 271.36 | 10.72 |
| DeKegel-RF | k-shot | 2 | 1.065 [1.060, 1.070] | Holm p = 1 | 402.19 | 8.39 |
| MID | k-shot | 3 | 1.079 [1.037, 1.122] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 3 | 1.079 [1.037, 1.122] | Holm p = 1 | 719.59 | 2.55 |
| Singles-ridge | k-shot | 5 | 1.083 [1.025, 1.144] | Holm p = 1 | 295.15 | 1.42 |
| scBIG-module-ridge | k-shot | 6 | 1.085 [1.042, 1.130] | Holm p = 1 | 369.09 | 2.70 |
| MIN | k-shot | 7 | 1.087 [1.047, 1.130] | Holm p = 1 | 258.65 | 1.39 |
| ADD | k-shot | 8 | 1.092 [1.050, 1.135] | Holm p = 1 | 258.21 | 1.38 |
| NG-MC | k-shot | 9 | 1.094 [1.046, 1.143] | Holm p = 1 | 412.61 | 6.92 |
| FS_LIN5_lam | k-shot | 10 | 1.097 [1.019, 1.181] | Holm p = 1 | 258.07 | 1.31 |
| UCE-33L-ridge | k-shot | 11 | 1.098 [1.033, 1.168] | Holm p = 1 | 415.40 | 2.58 |
| Geneformer-v2-ridge | k-shot | 12 | 1.101 [1.038, 1.167] | Holm p = 1 | 415.00 | 2.58 |
| GeneCompass-ridge | k-shot | 13 | 1.111 [1.061, 1.165] | Holm p = 1 | 413.49 | 2.48 |
| scFoundation-ridge | k-shot | 14 | 1.116 [1.060, 1.175] | Holm p = 1 | 415.68 | 2.34 |
| Geneformer-104M-ridge | k-shot | 15 | 1.117 [1.092, 1.142] | Holm p = 1 | 436.43 | 2.72 |
| scGPT-pancancer-ridge | k-shot | 16 | 1.129 [1.068, 1.193] | Holm p = 1 | 413.54 | 2.47 |
| CellGemma-A-token (embedding baseline) | k-shot | 17 | 1.144 [1.093, 1.197] | Holm p = 1 | 560.18 | 3.34 |
| scGPT-human-ridge | k-shot | 18 | 1.153 [1.099, 1.208] | Holm p = 1 | 414.30 | 2.41 |
| scPRINT-ridge | k-shot | 19 | 1.156 [1.094, 1.221] | Holm p = 1 | 414.61 | 2.23 |
| SCimilarity-ridge | k-shot | 20 | 1.172 [1.134, 1.211] | Holm p = 1 | 505.31 | 2.41 |
| scGPT-PCA-ridge | k-shot | 21 | 1.181 [1.158, 1.205] | Holm p = 1 | 398.89 | 2.55 |
| AE-Linear | k-shot | 22 | 1.224 [1.166, 1.284] | Holm p = 1 | 542.74 | 3.41 |
| GEARS-fitness | k-shot | 23 | 1.229 [1.200, 1.259] | Holm p = 1 | 835.38 | 18.81 |
| ESM2-ridge | k-shot | 24 | 1.236 [1.166, 1.310] | Holm p = 1 | 410.77 | 1.91 |
| GenePT-ridge | k-shot | 25 | 1.243 [1.180, 1.308] | Holm p = 1 | 425.59 | 1.92 |
| GenePert | k-shot | 26 | 1.414 [1.332, 1.501] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 5, unknown

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 271.36 | 10.72 |
| MID | k-shot | 2 | 1.382 [1.201, 1.589] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 2 | 1.382 [1.201, 1.589] | Holm p = 1 | 719.59 | 2.55 |
| MIN | k-shot | 4 | 1.400 [1.215, 1.614] | Holm p = 1 | 258.65 | 1.39 |
| ADD | k-shot | 5 | 1.428 [1.231, 1.657] | Holm p = 1 | 258.21 | 1.38 |
| NG-MC | k-shot | 6 | 1.434 [1.228, 1.674] | Holm p = 1 | 412.61 | 6.92 |
| Singles-ridge | k-shot | 7 | 1.440 [1.211, 1.712] | Holm p = 1 | 295.15 | 1.42 |
| scFoundation-ridge | k-shot | 8 | 1.451 [1.210, 1.739] | Holm p = 1 | 415.68 | 2.34 |
| UCE-33L-ridge | k-shot | 9 | 1.455 [1.213, 1.744] | Holm p = 1 | 415.40 | 2.58 |
| FS_LIN5_lam | k-shot | 10 | 1.459 [1.193, 1.784] | Holm p = 1 | 258.07 | 1.31 |
| Geneformer-v2-ridge | k-shot | 11 | 1.466 [1.213, 1.772] | Holm p = 1 | 415.00 | 2.58 |
| scBIG-module-ridge | k-shot | 12 | 1.473 [1.258, 1.725] | Holm p = 1 | 369.09 | 2.70 |
| scGPT-pancancer-ridge | k-shot | 12 | 1.473 [1.230, 1.764] | Holm p = 1 | 413.54 | 2.47 |
| GeneCompass-ridge | k-shot | 14 | 1.507 [1.297, 1.752] | Holm p = 1 | 413.49 | 2.48 |
| Geneformer-104M-ridge | k-shot | 15 | 1.526 [1.280, 1.818] | Holm p = 1 | 436.43 | 2.72 |
| scGPT-human-ridge | k-shot | 16 | 1.536 [1.293, 1.825] | Holm p = 1 | 414.30 | 2.41 |
| scGPT-PCA-ridge | k-shot | 17 | 1.541 [1.362, 1.744] | Holm p = 1 | 398.89 | 2.55 |
| SCimilarity-ridge | k-shot | 18 | 1.566 [1.343, 1.825] | Holm p = 1 | 505.31 | 2.41 |
| scPRINT-ridge | k-shot | 19 | 1.571 [1.293, 1.908] | Holm p = 1 | 414.61 | 2.23 |
| CellGemma-A-token (embedding baseline) | k-shot | 20 | 1.574 [1.411, 1.757] | Holm p = 1 | 560.18 | 3.34 |
| ESM2-ridge | k-shot | 21 | 1.584 [1.276, 1.966] | Holm p = 1 | 410.77 | 1.91 |
| AE-Linear | k-shot | 22 | 1.608 [1.402, 1.846] | Holm p = 1 | 542.74 | 3.41 |
| DeKegel-RF | k-shot | 23 | 1.653 [1.411, 1.937] | Holm p = 1 | 402.19 | 8.39 |
| GenePT-ridge | k-shot | 24 | 1.815 [1.542, 2.136] | Holm p = 1 | 425.59 | 1.92 |
| GenePert | k-shot | 25 | 2.021 [1.743, 2.343] | Holm p = 1 | 795.48 | 233.98 |
| GEARS-fitness | k-shot | 26 | 2.112 [1.876, 2.378] | Holm p = 1 | 835.38 | 18.81 |

#### Retrospective SHEN26, k = 10, high

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 271.36 | 10.72 |
| CellGemma-A-token (embedding baseline) | k-shot | 2 | 1.172 [1.100, 1.248] | Holm p = 1 | 560.18 | 3.34 |
| MID | k-shot | 3 | 1.198 [1.197, 1.199] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 3 | 1.198 [1.197, 1.199] | Holm p = 1 | 719.59 | 2.55 |
| Geneformer-104M-ridge | k-shot | 3 | 1.198 [1.144, 1.255] | Holm p = 1 | 436.43 | 2.72 |
| MIN | k-shot | 6 | 1.201 [1.189, 1.214] | Holm p = 1 | 258.65 | 1.39 |
| SCimilarity-ridge | k-shot | 7 | 1.202 [1.174, 1.232] | Holm p = 1 | 505.31 | 2.41 |
| ADD | k-shot | 8 | 1.205 [1.192, 1.218] | Holm p = 1 | 258.21 | 1.38 |
| scGPT-human-ridge | k-shot | 9 | 1.223 [1.190, 1.255] | Holm p = 1 | 414.30 | 2.41 |
| scGPT-pancancer-ridge | k-shot | 10 | 1.224 [1.206, 1.242] | Holm p = 1 | 413.54 | 2.47 |
| Singles-ridge | k-shot | 11 | 1.230 [1.215, 1.245] | Holm p = 1 | 295.15 | 1.42 |
| Geneformer-v2-ridge | k-shot | 12 | 1.232 [1.217, 1.247] | Holm p = 1 | 415.00 | 2.58 |
| scGPT-PCA-ridge | k-shot | 13 | 1.243 [1.218, 1.270] | Holm p = 1 | 398.89 | 2.55 |
| UCE-33L-ridge | k-shot | 14 | 1.244 [1.240, 1.247] | Holm p = 1 | 415.40 | 2.58 |
| FS_LIN5_lam | k-shot | 15 | 1.247 [1.243, 1.250] | Holm p = 1 | 258.07 | 1.31 |
| GeneCompass-ridge | k-shot | 16 | 1.249 [1.223, 1.275] | Holm p = 1 | 413.49 | 2.48 |
| scFoundation-ridge | k-shot | 17 | 1.251 [1.241, 1.261] | Holm p = 1 | 415.68 | 2.34 |
| scBIG-module-ridge | k-shot | 18 | 1.253 [1.230, 1.275] | Holm p = 1 | 369.09 | 2.70 |
| scPRINT-ridge | k-shot | 19 | 1.260 [1.228, 1.293] | Holm p = 1 | 414.61 | 2.23 |
| ESM2-ridge | k-shot | 20 | 1.291 [1.254, 1.329] | Holm p = 1 | 410.77 | 1.91 |
| DeKegel-RF | k-shot | 21 | 1.301 [1.250, 1.354] | Holm p = 1 | 402.19 | 8.39 |
| NG-MC | k-shot | 22 | 1.303 [1.269, 1.337] | Holm p = 1 | 412.61 | 6.92 |
| AE-Linear | k-shot | 23 | 1.318 [1.271, 1.366] | Holm p = 1 | 542.74 | 3.41 |
| GEARS-fitness | k-shot | 24 | 1.383 [1.379, 1.387] | Holm p = 1 | 835.38 | 18.81 |
| GenePT-ridge | k-shot | 25 | 1.443 [1.422, 1.464] | Holm p = 1 | 425.59 | 1.92 |
| GenePert | k-shot | 26 | 1.511 [1.472, 1.551] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 10, low

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 0.999 [0.999, 1.000] |  | 271.36 | 10.72 |
| CellGemma-A-token (embedding baseline) | k-shot | 2 | 1.178 [1.118, 1.241] | Holm p = 1 | 560.18 | 3.34 |
| scBIG-module-ridge | k-shot | 3 | 1.191 [1.121, 1.266] | Holm p = 1 | 369.09 | 2.70 |
| MIN | k-shot | 4 | 1.197 [1.116, 1.283] | Holm p = 1 | 258.65 | 1.39 |
| MID | k-shot | 5 | 1.198 [1.113, 1.289] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 5 | 1.198 [1.113, 1.289] | Holm p = 1 | 719.59 | 2.55 |
| GeneCompass-ridge | k-shot | 7 | 1.199 [1.102, 1.304] | Holm p = 1 | 413.49 | 2.48 |
| FS_LIN5_lam | k-shot | 8 | 1.204 [1.125, 1.288] | Holm p = 1 | 258.07 | 1.31 |
| NG-MC | k-shot | 9 | 1.208 [1.117, 1.306] | Holm p = 1 | 412.61 | 6.92 |
| ADD | k-shot | 10 | 1.210 [1.119, 1.307] | Holm p = 1 | 258.21 | 1.38 |
| Singles-ridge | k-shot | 11 | 1.214 [1.126, 1.310] | Holm p = 1 | 295.15 | 1.42 |
| UCE-33L-ridge | k-shot | 12 | 1.217 [1.125, 1.317] | Holm p = 1 | 415.40 | 2.58 |
| Geneformer-v2-ridge | k-shot | 13 | 1.220 [1.128, 1.319] | Holm p = 1 | 415.00 | 2.58 |
| scPRINT-ridge | k-shot | 14 | 1.222 [1.155, 1.292] | Holm p = 1 | 414.61 | 2.23 |
| scFoundation-ridge | k-shot | 15 | 1.225 [1.140, 1.317] | Holm p = 1 | 415.68 | 2.34 |
| scGPT-PCA-ridge | k-shot | 16 | 1.243 [1.134, 1.364] | Holm p = 1 | 398.89 | 2.55 |
| ESM2-ridge | k-shot | 17 | 1.251 [1.143, 1.369] | Holm p = 1 | 410.77 | 1.91 |
| DeKegel-RF | k-shot | 18 | 1.256 [1.199, 1.316] | Holm p = 1 | 402.19 | 8.39 |
| Geneformer-104M-ridge | k-shot | 19 | 1.257 [1.173, 1.347] | Holm p = 1 | 436.43 | 2.72 |
| scGPT-human-ridge | k-shot | 20 | 1.261 [1.167, 1.362] | Holm p = 1 | 414.30 | 2.41 |
| scGPT-pancancer-ridge | k-shot | 21 | 1.314 [1.217, 1.420] | Holm p = 1 | 413.54 | 2.47 |
| SCimilarity-ridge | k-shot | 22 | 1.350 [1.271, 1.435] | Holm p = 1 | 505.31 | 2.41 |
| AE-Linear | k-shot | 23 | 1.398 [1.298, 1.505] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 24 | 1.442 [1.337, 1.555] | Holm p = 1 | 425.59 | 1.92 |
| GEARS-fitness | k-shot | 25 | 1.628 [1.569, 1.690] | Holm p = 1 | 835.38 | 18.81 |
| GenePert | k-shot | 26 | 1.715 [1.619, 1.817] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 10, mid

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| DeKegel-RF | k-shot | 1 | 0.986 [0.983, 0.989] |  | 402.19 | 8.39 |
| NetProp | k-shot | 2 | 1.000 [0.999, 1.000] | Holm p = 1 | 271.36 | 10.72 |
| MIN | k-shot | 3 | 1.016 [1.003, 1.028] | Holm p = 1 | 258.65 | 1.39 |
| MID | k-shot | 3 | 1.016 [1.002, 1.030] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 3 | 1.016 [1.002, 1.030] | Holm p = 1 | 719.59 | 2.55 |
| ADD | k-shot | 6 | 1.021 [1.007, 1.036] | Holm p = 1 | 258.21 | 1.38 |
| FS_LIN5_lam | k-shot | 7 | 1.022 [1.002, 1.043] | Holm p = 1 | 258.07 | 1.31 |
| NG-MC | k-shot | 8 | 1.023 [1.007, 1.040] | Holm p = 1 | 412.61 | 6.92 |
| Singles-ridge | k-shot | 8 | 1.023 [1.006, 1.041] | Holm p = 1 | 295.15 | 1.42 |
| scBIG-module-ridge | k-shot | 10 | 1.030 [1.019, 1.041] | Holm p = 1 | 369.09 | 2.70 |
| Geneformer-v2-ridge | k-shot | 10 | 1.030 [1.016, 1.045] | Holm p = 1 | 415.00 | 2.58 |
| UCE-33L-ridge | k-shot | 12 | 1.035 [1.011, 1.058] | Holm p = 1 | 415.40 | 2.58 |
| Geneformer-104M-ridge | k-shot | 13 | 1.039 [1.033, 1.046] | Holm p = 1 | 436.43 | 2.72 |
| GeneCompass-ridge | k-shot | 14 | 1.044 [1.026, 1.062] | Holm p = 1 | 413.49 | 2.48 |
| scFoundation-ridge | k-shot | 15 | 1.054 [1.037, 1.071] | Holm p = 1 | 415.68 | 2.34 |
| scGPT-pancancer-ridge | k-shot | 16 | 1.059 [1.041, 1.077] | Holm p = 1 | 413.54 | 2.47 |
| CellGemma-A-token (embedding baseline) | k-shot | 17 | 1.062 [1.033, 1.092] | Holm p = 1 | 560.18 | 3.34 |
| scGPT-human-ridge | k-shot | 18 | 1.082 [1.079, 1.086] | Holm p = 1 | 414.30 | 2.41 |
| SCimilarity-ridge | k-shot | 19 | 1.086 [1.076, 1.095] | Holm p = 1 | 505.31 | 2.41 |
| scPRINT-ridge | k-shot | 19 | 1.086 [1.080, 1.093] | Holm p = 1 | 414.61 | 2.23 |
| scGPT-PCA-ridge | k-shot | 21 | 1.096 [1.083, 1.108] | Holm p = 1 | 398.89 | 2.55 |
| GEARS-fitness | k-shot | 22 | 1.143 [1.095, 1.192] | Holm p = 1 | 835.38 | 18.81 |
| ESM2-ridge | k-shot | 23 | 1.155 [1.121, 1.190] | Holm p = 1 | 410.77 | 1.91 |
| AE-Linear | k-shot | 24 | 1.156 [1.135, 1.178] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 25 | 1.193 [1.159, 1.228] | Holm p = 1 | 425.59 | 1.92 |
| GenePert | k-shot | 26 | 1.284 [1.233, 1.337] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 10, unknown

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 271.36 | 10.72 |
| MIN | k-shot | 2 | 1.312 [1.152, 1.493] | Holm p = 1 | 258.65 | 1.39 |
| MID | k-shot | 3 | 1.314 [1.156, 1.493] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 3 | 1.314 [1.156, 1.493] | Holm p = 1 | 719.59 | 2.55 |
| ADD | k-shot | 5 | 1.333 [1.171, 1.517] | Holm p = 1 | 258.21 | 1.38 |
| NG-MC | k-shot | 6 | 1.336 [1.172, 1.522] | Holm p = 1 | 412.61 | 6.92 |
| FS_LIN5_lam | k-shot | 7 | 1.344 [1.171, 1.543] | Holm p = 1 | 258.07 | 1.31 |
| UCE-33L-ridge | k-shot | 8 | 1.352 [1.182, 1.547] | Holm p = 1 | 415.40 | 2.58 |
| Singles-ridge | k-shot | 9 | 1.356 [1.183, 1.554] | Holm p = 1 | 295.15 | 1.42 |
| scFoundation-ridge | k-shot | 10 | 1.368 [1.182, 1.583] | Holm p = 1 | 415.68 | 2.34 |
| scGPT-pancancer-ridge | k-shot | 11 | 1.370 [1.205, 1.557] | Holm p = 1 | 413.54 | 2.47 |
| Geneformer-v2-ridge | k-shot | 12 | 1.373 [1.189, 1.585] | Holm p = 1 | 415.00 | 2.58 |
| GeneCompass-ridge | k-shot | 13 | 1.397 [1.244, 1.569] | Holm p = 1 | 413.49 | 2.48 |
| scBIG-module-ridge | k-shot | 14 | 1.401 [1.223, 1.605] | Holm p = 1 | 369.09 | 2.70 |
| Geneformer-104M-ridge | k-shot | 15 | 1.419 [1.235, 1.629] | Holm p = 1 | 436.43 | 2.72 |
| scGPT-PCA-ridge | k-shot | 15 | 1.419 [1.258, 1.600] | Holm p = 1 | 398.89 | 2.55 |
| scGPT-human-ridge | k-shot | 17 | 1.428 [1.270, 1.605] | Holm p = 1 | 414.30 | 2.41 |
| SCimilarity-ridge | k-shot | 18 | 1.437 [1.269, 1.628] | Holm p = 1 | 505.31 | 2.41 |
| CellGemma-A-token (embedding baseline) | k-shot | 19 | 1.442 [1.355, 1.535] | Holm p = 1 | 560.18 | 3.34 |
| ESM2-ridge | k-shot | 20 | 1.444 [1.233, 1.692] | Holm p = 1 | 410.77 | 1.91 |
| scPRINT-ridge | k-shot | 21 | 1.455 [1.265, 1.674] | Holm p = 1 | 414.61 | 2.23 |
| AE-Linear | k-shot | 22 | 1.525 [1.365, 1.703] | Holm p = 1 | 542.74 | 3.41 |
| DeKegel-RF | k-shot | 23 | 1.527 [1.311, 1.779] | Holm p = 1 | 402.19 | 8.39 |
| GenePT-ridge | k-shot | 24 | 1.717 [1.509, 1.952] | Holm p = 1 | 425.59 | 1.92 |
| GenePert | k-shot | 25 | 1.760 [1.603, 1.931] | Holm p = 1 | 795.48 | 233.98 |
| GEARS-fitness | k-shot | 26 | 1.942 [1.764, 2.137] | Holm p = 1 | 835.38 | 18.81 |

#### Retrospective SHEN26, k = 20, high

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 271.36 | 10.72 |
| CellGemma-A-token (embedding baseline) | k-shot | 2 | 1.097 [1.087, 1.108] | Holm p = 1 | 560.18 | 3.34 |
| scGPT-human-ridge | k-shot | 3 | 1.123 [1.107, 1.139] | Holm p = 1 | 414.30 | 2.41 |
| MID | k-shot | 4 | 1.126 [1.092, 1.161] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 4 | 1.126 [1.092, 1.161] | Holm p = 1 | 719.59 | 2.55 |
| MIN | k-shot | 4 | 1.126 [1.085, 1.169] | Holm p = 1 | 258.65 | 1.39 |
| ADD | k-shot | 7 | 1.128 [1.101, 1.155] | Holm p = 1 | 258.21 | 1.38 |
| Geneformer-104M-ridge | k-shot | 8 | 1.132 [1.119, 1.145] | Holm p = 1 | 436.43 | 2.72 |
| scGPT-pancancer-ridge | k-shot | 9 | 1.136 [1.116, 1.155] | Holm p = 1 | 413.54 | 2.47 |
| Singles-ridge | k-shot | 9 | 1.136 [1.104, 1.169] | Holm p = 1 | 295.15 | 1.42 |
| SCimilarity-ridge | k-shot | 11 | 1.137 [1.125, 1.150] | Holm p = 1 | 505.31 | 2.41 |
| Geneformer-v2-ridge | k-shot | 12 | 1.140 [1.112, 1.169] | Holm p = 1 | 415.00 | 2.58 |
| FS_LIN5_lam | k-shot | 13 | 1.142 [1.093, 1.193] | Holm p = 1 | 258.07 | 1.31 |
| GeneCompass-ridge | k-shot | 14 | 1.144 [1.111, 1.178] | Holm p = 1 | 413.49 | 2.48 |
| UCE-33L-ridge | k-shot | 15 | 1.150 [1.111, 1.190] | Holm p = 1 | 415.40 | 2.58 |
| scFoundation-ridge | k-shot | 16 | 1.151 [1.119, 1.185] | Holm p = 1 | 415.68 | 2.34 |
| scBIG-module-ridge | k-shot | 17 | 1.160 [1.141, 1.180] | Holm p = 1 | 369.09 | 2.70 |
| scPRINT-ridge | k-shot | 18 | 1.163 [1.163, 1.164] | Holm p = 1 | 414.61 | 2.23 |
| scGPT-PCA-ridge | k-shot | 19 | 1.183 [1.181, 1.184] | Holm p = 1 | 398.89 | 2.55 |
| ESM2-ridge | k-shot | 20 | 1.210 [1.201, 1.218] | Holm p = 1 | 410.77 | 1.91 |
| DeKegel-RF | k-shot | 21 | 1.224 [1.223, 1.224] | Holm p = 1 | 402.19 | 8.39 |
| AE-Linear | k-shot | 22 | 1.226 [1.203, 1.250] | Holm p = 1 | 542.74 | 3.41 |
| NG-MC | k-shot | 23 | 1.233 [1.222, 1.245] | Holm p = 1 | 412.61 | 6.92 |
| GEARS-fitness | k-shot | 24 | 1.253 [1.246, 1.260] | Holm p = 1 | 835.38 | 18.81 |
| GenePT-ridge | k-shot | 25 | 1.313 [1.311, 1.314] | Holm p = 1 | 425.59 | 1.92 |
| GenePert | k-shot | 26 | 1.396 [1.352, 1.440] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 20, low

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 0.999 [0.999, 1.000] |  | 271.36 | 10.72 |
| CellGemma-A-token (embedding baseline) | k-shot | 2 | 1.075 [1.001, 1.156] | Holm p = 1 | 560.18 | 3.34 |
| GeneCompass-ridge | k-shot | 3 | 1.099 [1.003, 1.204] | Holm p = 1 | 413.49 | 2.48 |
| scBIG-module-ridge | k-shot | 4 | 1.102 [1.035, 1.172] | Holm p = 1 | 369.09 | 2.70 |
| MIN | k-shot | 5 | 1.110 [1.039, 1.185] | Holm p = 1 | 258.65 | 1.39 |
| FS_LIN5_lam | k-shot | 6 | 1.111 [1.034, 1.195] | Holm p = 1 | 258.07 | 1.31 |
| MID | k-shot | 7 | 1.112 [1.039, 1.190] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 7 | 1.112 [1.039, 1.190] | Holm p = 1 | 719.59 | 2.55 |
| ADD | k-shot | 9 | 1.117 [1.040, 1.199] | Holm p = 1 | 258.21 | 1.38 |
| Singles-ridge | k-shot | 10 | 1.118 [1.038, 1.204] | Holm p = 1 | 295.15 | 1.42 |
| UCE-33L-ridge | k-shot | 11 | 1.121 [1.042, 1.206] | Holm p = 1 | 415.40 | 2.58 |
| scPRINT-ridge | k-shot | 12 | 1.122 [1.067, 1.181] | Holm p = 1 | 414.61 | 2.23 |
| NG-MC | k-shot | 13 | 1.125 [1.040, 1.216] | Holm p = 1 | 412.61 | 6.92 |
| scFoundation-ridge | k-shot | 14 | 1.129 [1.055, 1.207] | Holm p = 1 | 415.68 | 2.34 |
| Geneformer-v2-ridge | k-shot | 14 | 1.129 [1.044, 1.221] | Holm p = 1 | 415.00 | 2.58 |
| scGPT-PCA-ridge | k-shot | 16 | 1.155 [1.074, 1.242] | Holm p = 1 | 398.89 | 2.55 |
| scGPT-human-ridge | k-shot | 17 | 1.158 [1.069, 1.255] | Holm p = 1 | 414.30 | 2.41 |
| ESM2-ridge | k-shot | 18 | 1.161 [1.082, 1.246] | Holm p = 1 | 410.77 | 1.91 |
| DeKegel-RF | k-shot | 19 | 1.162 [1.104, 1.224] | Holm p = 1 | 402.19 | 8.39 |
| Geneformer-104M-ridge | k-shot | 20 | 1.164 [1.086, 1.248] | Holm p = 1 | 436.43 | 2.72 |
| scGPT-pancancer-ridge | k-shot | 21 | 1.225 [1.136, 1.321] | Holm p = 1 | 413.54 | 2.47 |
| SCimilarity-ridge | k-shot | 22 | 1.241 [1.187, 1.297] | Holm p = 1 | 505.31 | 2.41 |
| AE-Linear | k-shot | 23 | 1.292 [1.216, 1.373] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 24 | 1.302 [1.230, 1.378] | Holm p = 1 | 425.59 | 1.92 |
| GEARS-fitness | k-shot | 25 | 1.464 [1.427, 1.502] | Holm p = 1 | 835.38 | 18.81 |
| GenePert | k-shot | 26 | 1.615 [1.543, 1.691] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 20, mid

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| DeKegel-RF | k-shot | 1 | 0.946 [0.941, 0.951] |  | 402.19 | 8.39 |
| MID | k-shot | 2 | 0.980 [0.968, 0.992] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 2 | 0.980 [0.968, 0.992] | Holm p = 1 | 719.59 | 2.55 |
| FS_LIN5_lam | k-shot | 2 | 0.980 [0.961, 0.999] | Holm p = 1 | 258.07 | 1.31 |
| Singles-ridge | k-shot | 2 | 0.980 [0.964, 0.998] | Holm p = 1 | 295.15 | 1.42 |
| MIN | k-shot | 6 | 0.981 [0.969, 0.992] | Holm p = 1 | 258.65 | 1.39 |
| ADD | k-shot | 6 | 0.981 [0.968, 0.994] | Holm p = 1 | 258.21 | 1.38 |
| NG-MC | k-shot | 8 | 0.986 [0.967, 1.005] | Holm p = 1 | 412.61 | 6.92 |
| Geneformer-v2-ridge | k-shot | 9 | 0.989 [0.975, 1.003] | Holm p = 1 | 415.00 | 2.58 |
| UCE-33L-ridge | k-shot | 10 | 0.991 [0.970, 1.012] | Holm p = 1 | 415.40 | 2.58 |
| scBIG-module-ridge | k-shot | 10 | 0.991 [0.981, 1.002] | Holm p = 1 | 369.09 | 2.70 |
| GeneCompass-ridge | k-shot | 12 | 0.999 [0.979, 1.019] | Holm p = 1 | 413.49 | 2.48 |
| NetProp | k-shot | 13 | 1.000 [1.000, 1.000] | Holm p = 1 | 271.36 | 10.72 |
| Geneformer-104M-ridge | k-shot | 14 | 1.004 [0.999, 1.010] | Holm p = 1 | 436.43 | 2.72 |
| scFoundation-ridge | k-shot | 15 | 1.009 [0.995, 1.022] | Holm p = 1 | 415.68 | 2.34 |
| CellGemma-A-token (embedding baseline) | k-shot | 16 | 1.017 [0.971, 1.064] | Holm p = 1 | 560.18 | 3.34 |
| scGPT-pancancer-ridge | k-shot | 17 | 1.023 [1.013, 1.033] | Holm p = 1 | 413.54 | 2.47 |
| scGPT-human-ridge | k-shot | 18 | 1.037 [1.037, 1.038] | Holm p = 1 | 414.30 | 2.41 |
| scPRINT-ridge | k-shot | 19 | 1.041 [1.039, 1.043] | Holm p = 1 | 414.61 | 2.23 |
| SCimilarity-ridge | k-shot | 20 | 1.048 [1.033, 1.063] | Holm p = 1 | 505.31 | 2.41 |
| GEARS-fitness | k-shot | 21 | 1.064 [1.013, 1.118] | Holm p = 1 | 835.38 | 18.81 |
| scGPT-PCA-ridge | k-shot | 22 | 1.069 [1.062, 1.076] | Holm p = 1 | 398.89 | 2.55 |
| ESM2-ridge | k-shot | 23 | 1.108 [1.081, 1.134] | Holm p = 1 | 410.77 | 1.91 |
| AE-Linear | k-shot | 24 | 1.112 [1.101, 1.122] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 25 | 1.131 [1.113, 1.148] | Holm p = 1 | 425.59 | 1.92 |
| GenePert | k-shot | 26 | 1.236 [1.208, 1.264] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 20, unknown

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 271.36 | 10.72 |
| MIN | k-shot | 2 | 1.230 [1.086, 1.393] | Holm p = 1 | 258.65 | 1.39 |
| MID | k-shot | 3 | 1.235 [1.089, 1.401] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 3 | 1.235 [1.089, 1.401] | Holm p = 1 | 719.59 | 2.55 |
| FS_LIN5_lam | k-shot | 5 | 1.244 [1.082, 1.430] | Holm p = 1 | 258.07 | 1.31 |
| ADD | k-shot | 5 | 1.244 [1.094, 1.415] | Holm p = 1 | 258.21 | 1.38 |
| UCE-33L-ridge | k-shot | 7 | 1.248 [1.098, 1.417] | Holm p = 1 | 415.40 | 2.58 |
| Singles-ridge | k-shot | 8 | 1.252 [1.092, 1.436] | Holm p = 1 | 295.15 | 1.42 |
| scFoundation-ridge | k-shot | 9 | 1.258 [1.090, 1.452] | Holm p = 1 | 415.68 | 2.34 |
| NG-MC | k-shot | 10 | 1.259 [1.097, 1.446] | Holm p = 1 | 412.61 | 6.92 |
| Geneformer-v2-ridge | k-shot | 11 | 1.265 [1.099, 1.455] | Holm p = 1 | 415.00 | 2.58 |
| scGPT-pancancer-ridge | k-shot | 12 | 1.278 [1.127, 1.449] | Holm p = 1 | 413.54 | 2.47 |
| GeneCompass-ridge | k-shot | 13 | 1.288 [1.141, 1.453] | Holm p = 1 | 413.49 | 2.48 |
| scBIG-module-ridge | k-shot | 14 | 1.301 [1.141, 1.482] | Holm p = 1 | 369.09 | 2.70 |
| scGPT-human-ridge | k-shot | 15 | 1.314 [1.170, 1.475] | Holm p = 1 | 414.30 | 2.41 |
| Geneformer-104M-ridge | k-shot | 16 | 1.334 [1.154, 1.541] | Holm p = 1 | 436.43 | 2.72 |
| SCimilarity-ridge | k-shot | 17 | 1.338 [1.181, 1.515] | Holm p = 1 | 505.31 | 2.41 |
| scGPT-PCA-ridge | k-shot | 17 | 1.338 [1.207, 1.484] | Holm p = 1 | 398.89 | 2.55 |
| ESM2-ridge | k-shot | 19 | 1.340 [1.149, 1.562] | Holm p = 1 | 410.77 | 1.91 |
| scPRINT-ridge | k-shot | 20 | 1.346 [1.178, 1.537] | Holm p = 1 | 414.61 | 2.23 |
| CellGemma-A-token (embedding baseline) | k-shot | 20 | 1.346 [1.228, 1.476] | Holm p = 1 | 560.18 | 3.34 |
| AE-Linear | k-shot | 22 | 1.411 [1.289, 1.545] | Holm p = 1 | 542.74 | 3.41 |
| DeKegel-RF | k-shot | 23 | 1.441 [1.241, 1.674] | Holm p = 1 | 402.19 | 8.39 |
| GenePT-ridge | k-shot | 24 | 1.545 [1.408, 1.694] | Holm p = 1 | 425.59 | 1.92 |
| GenePert | k-shot | 25 | 1.641 [1.539, 1.750] | Holm p = 1 | 795.48 | 233.98 |
| GEARS-fitness | k-shot | 26 | 1.768 [1.630, 1.919] | Holm p = 1 | 835.38 | 18.81 |

#### Retrospective SHEN26, k = 50, high

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| CellGemma-A-token (embedding baseline) | k-shot | 1 | 0.972 [0.947, 0.997] |  | 560.18 | 3.34 |
| scGPT-human-ridge | k-shot | 2 | 0.977 [0.969, 0.984] | Holm p = 1 | 414.30 | 2.41 |
| Geneformer-104M-ridge | k-shot | 3 | 0.987 [0.951, 1.023] | Holm p = 1 | 436.43 | 2.72 |
| MIN | k-shot | 4 | 0.989 [0.985, 0.994] | Holm p = 1 | 258.65 | 1.39 |
| MID | k-shot | 5 | 0.990 [0.989, 0.990] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 5 | 0.990 [0.989, 0.990] | Holm p = 1 | 719.59 | 2.55 |
| ADD | k-shot | 5 | 0.990 [0.985, 0.995] | Holm p = 1 | 258.21 | 1.38 |
| scGPT-pancancer-ridge | k-shot | 8 | 0.991 [0.986, 0.995] | Holm p = 1 | 413.54 | 2.47 |
| Singles-ridge | k-shot | 8 | 0.991 [0.987, 0.995] | Holm p = 1 | 295.15 | 1.42 |
| FS_LIN5_lam | k-shot | 10 | 0.992 [0.987, 0.996] | Holm p = 1 | 258.07 | 1.31 |
| Geneformer-v2-ridge | k-shot | 11 | 0.997 [0.994, 0.999] | Holm p = 1 | 415.00 | 2.58 |
| SCimilarity-ridge | k-shot | 11 | 0.997 [0.993, 1.001] | Holm p = 1 | 505.31 | 2.41 |
| GeneCompass-ridge | k-shot | 13 | 0.998 [0.996, 1.000] | Holm p = 1 | 413.49 | 2.48 |
| NetProp | k-shot | 14 | 1.000 [1.000, 1.000] | Holm p = 1 | 271.36 | 10.72 |
| scFoundation-ridge | k-shot | 15 | 1.003 [0.997, 1.008] | Holm p = 1 | 415.68 | 2.34 |
| UCE-33L-ridge | k-shot | 15 | 1.003 [0.999, 1.008] | Holm p = 1 | 415.40 | 2.58 |
| scBIG-module-ridge | k-shot | 17 | 1.015 [1.010, 1.021] | Holm p = 1 | 369.09 | 2.70 |
| scPRINT-ridge | k-shot | 18 | 1.020 [0.997, 1.043] | Holm p = 1 | 414.61 | 2.23 |
| scGPT-PCA-ridge | k-shot | 19 | 1.035 [1.008, 1.062] | Holm p = 1 | 398.89 | 2.55 |
| ESM2-ridge | k-shot | 20 | 1.055 [1.025, 1.087] | Holm p = 1 | 410.77 | 1.91 |
| AE-Linear | k-shot | 21 | 1.073 [1.029, 1.119] | Holm p = 1 | 542.74 | 3.41 |
| DeKegel-RF | k-shot | 22 | 1.086 [1.050, 1.123] | Holm p = 1 | 402.19 | 8.39 |
| NG-MC | k-shot | 23 | 1.087 [1.076, 1.099] | Holm p = 1 | 412.61 | 6.92 |
| GEARS-fitness | k-shot | 24 | 1.125 [1.110, 1.139] | Holm p = 1 | 835.38 | 18.81 |
| GenePT-ridge | k-shot | 25 | 1.150 [1.140, 1.159] | Holm p = 1 | 425.59 | 1.92 |
| GenePert | k-shot | 26 | 1.217 [1.157, 1.280] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 50, low

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| CellGemma-A-token (embedding baseline) | k-shot | 1 | 0.969 [0.897, 1.046] |  | 560.18 | 3.34 |
| GeneCompass-ridge | k-shot | 2 | 0.972 [0.891, 1.060] | Holm p = 1 | 413.49 | 2.48 |
| scBIG-module-ridge | k-shot | 3 | 0.973 [0.912, 1.038] | Holm p = 1 | 369.09 | 2.70 |
| FS_LIN5_lam | k-shot | 4 | 0.986 [0.924, 1.052] | Holm p = 1 | 258.07 | 1.31 |
| MIN | k-shot | 5 | 0.987 [0.926, 1.052] | Holm p = 1 | 258.65 | 1.39 |
| NG-MC | k-shot | 6 | 0.988 [0.922, 1.058] | Holm p = 1 | 412.61 | 6.92 |
| scPRINT-ridge | k-shot | 7 | 0.989 [0.945, 1.034] | Holm p = 1 | 414.61 | 2.23 |
| MID | k-shot | 7 | 0.989 [0.927, 1.055] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 7 | 0.989 [0.927, 1.055] | Holm p = 1 | 719.59 | 2.55 |
| Singles-ridge | k-shot | 10 | 0.990 [0.927, 1.058] | Holm p = 1 | 295.15 | 1.42 |
| ADD | k-shot | 11 | 0.991 [0.928, 1.059] | Holm p = 1 | 258.21 | 1.38 |
| UCE-33L-ridge | k-shot | 12 | 0.993 [0.927, 1.063] | Holm p = 1 | 415.40 | 2.58 |
| Geneformer-v2-ridge | k-shot | 13 | 0.996 [0.927, 1.070] | Holm p = 1 | 415.00 | 2.58 |
| NetProp | k-shot | 14 | 0.998 [0.998, 0.998] | Holm p = 1 | 271.36 | 10.72 |
| scFoundation-ridge | k-shot | 15 | 0.999 [0.942, 1.058] | Holm p = 1 | 415.68 | 2.34 |
| scGPT-PCA-ridge | k-shot | 16 | 1.025 [0.948, 1.108] | Holm p = 1 | 398.89 | 2.55 |
| scGPT-human-ridge | k-shot | 16 | 1.025 [0.947, 1.110] | Holm p = 1 | 414.30 | 2.41 |
| Geneformer-104M-ridge | k-shot | 18 | 1.030 [0.963, 1.101] | Holm p = 1 | 436.43 | 2.72 |
| ESM2-ridge | k-shot | 19 | 1.034 [0.959, 1.114] | Holm p = 1 | 410.77 | 1.91 |
| DeKegel-RF | k-shot | 20 | 1.036 [1.000, 1.075] | Holm p = 1 | 402.19 | 8.39 |
| scGPT-pancancer-ridge | k-shot | 21 | 1.083 [1.011, 1.161] | Holm p = 1 | 413.54 | 2.47 |
| SCimilarity-ridge | k-shot | 22 | 1.117 [1.058, 1.180] | Holm p = 1 | 505.31 | 2.41 |
| AE-Linear | k-shot | 23 | 1.149 [1.084, 1.218] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 24 | 1.158 [1.084, 1.237] | Holm p = 1 | 425.59 | 1.92 |
| GEARS-fitness | k-shot | 25 | 1.338 [1.303, 1.374] | Holm p = 1 | 835.38 | 18.81 |
| GenePert | k-shot | 26 | 1.444 [1.392, 1.497] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 50, mid

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| DeKegel-RF | k-shot | 1 | 0.872 [0.867, 0.878] |  | 402.19 | 8.39 |
| FS_LIN5_lam | k-shot | 2 | 0.903 [0.889, 0.918] | Holm p = 1 | 258.07 | 1.31 |
| Singles-ridge | k-shot | 3 | 0.904 [0.889, 0.920] | Holm p = 1 | 295.15 | 1.42 |
| MIN | k-shot | 3 | 0.904 [0.891, 0.918] | Holm p = 1 | 258.65 | 1.39 |
| MID | k-shot | 5 | 0.905 [0.891, 0.919] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 5 | 0.905 [0.891, 0.919] | Holm p = 1 | 719.59 | 2.55 |
| ADD | k-shot | 5 | 0.905 [0.890, 0.920] | Holm p = 1 | 258.21 | 1.38 |
| NG-MC | k-shot | 8 | 0.907 [0.887, 0.927] | Holm p = 1 | 412.61 | 6.92 |
| scBIG-module-ridge | k-shot | 9 | 0.912 [0.901, 0.922] | Holm p = 1 | 369.09 | 2.70 |
| UCE-33L-ridge | k-shot | 10 | 0.913 [0.893, 0.934] | Holm p = 1 | 415.40 | 2.58 |
| Geneformer-v2-ridge | k-shot | 10 | 0.913 [0.897, 0.930] | Holm p = 1 | 415.00 | 2.58 |
| GeneCompass-ridge | k-shot | 12 | 0.923 [0.907, 0.940] | Holm p = 1 | 413.49 | 2.48 |
| Geneformer-104M-ridge | k-shot | 13 | 0.927 [0.926, 0.927] | Holm p = 1 | 436.43 | 2.72 |
| scFoundation-ridge | k-shot | 14 | 0.931 [0.920, 0.943] | Holm p = 1 | 415.68 | 2.34 |
| scGPT-pancancer-ridge | k-shot | 15 | 0.943 [0.929, 0.956] | Holm p = 1 | 413.54 | 2.47 |
| CellGemma-A-token (embedding baseline) | k-shot | 16 | 0.947 [0.899, 0.998] | Holm p = 1 | 560.18 | 3.34 |
| scPRINT-ridge | k-shot | 17 | 0.959 [0.954, 0.965] | Holm p = 1 | 414.61 | 2.23 |
| scGPT-human-ridge | k-shot | 18 | 0.960 [0.957, 0.964] | Holm p = 1 | 414.30 | 2.41 |
| SCimilarity-ridge | k-shot | 19 | 0.972 [0.951, 0.992] | Holm p = 1 | 505.31 | 2.41 |
| scGPT-PCA-ridge | k-shot | 20 | 0.984 [0.973, 0.995] | Holm p = 1 | 398.89 | 2.55 |
| GEARS-fitness | k-shot | 21 | 0.994 [0.959, 1.031] | Holm p = 1 | 835.38 | 18.81 |
| NetProp | k-shot | 22 | 0.999 [0.998, 1.000] | Holm p = 1 | 271.36 | 10.72 |
| ESM2-ridge | k-shot | 23 | 1.025 [0.997, 1.054] | Holm p = 1 | 410.77 | 1.91 |
| AE-Linear | k-shot | 24 | 1.030 [1.011, 1.050] | Holm p = 1 | 542.74 | 3.41 |
| GenePT-ridge | k-shot | 25 | 1.048 [1.019, 1.077] | Holm p = 1 | 425.59 | 1.92 |
| GenePert | k-shot | 26 | 1.142 [1.109, 1.177] | Holm p = 1 | 795.48 | 233.98 |

#### Retrospective SHEN26, k = 50, unknown

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  | 271.36 | 10.72 |
| UCE-33L-ridge | k-shot | 2 | 1.015 [0.949, 1.086] | Holm p = 1 | 415.40 | 2.58 |
| MIN | k-shot | 3 | 1.017 [0.945, 1.094] | Holm p = 1 | 258.65 | 1.39 |
| FS_LIN5_lam | k-shot | 3 | 1.017 [0.944, 1.095] | Holm p = 1 | 258.07 | 1.31 |
| MID | k-shot | 5 | 1.019 [0.947, 1.097] | Holm p = 1 | 260.62 | 1.33 |
| Opal-v1-API-K562 | k-shot | 5 | 1.019 [0.947, 1.097] | Holm p = 1 | 719.59 | 2.55 |
| NG-MC | k-shot | 7 | 1.021 [0.942, 1.107] | Holm p = 1 | 412.61 | 6.92 |
| ADD | k-shot | 8 | 1.022 [0.949, 1.100] | Holm p = 1 | 258.21 | 1.38 |
| Singles-ridge | k-shot | 8 | 1.022 [0.948, 1.101] | Holm p = 1 | 295.15 | 1.42 |
| scFoundation-ridge | k-shot | 8 | 1.022 [0.944, 1.106] | Holm p = 1 | 415.68 | 2.34 |
| Geneformer-v2-ridge | k-shot | 11 | 1.032 [0.948, 1.123] | Holm p = 1 | 415.00 | 2.58 |
| scGPT-pancancer-ridge | k-shot | 12 | 1.038 [0.969, 1.113] | Holm p = 1 | 413.54 | 2.47 |
| GeneCompass-ridge | k-shot | 13 | 1.053 [0.992, 1.117] | Holm p = 1 | 413.49 | 2.48 |
| scBIG-module-ridge | k-shot | 14 | 1.066 [0.981, 1.158] | Holm p = 1 | 369.09 | 2.70 |
| scGPT-human-ridge | k-shot | 15 | 1.078 [1.012, 1.148] | Holm p = 1 | 414.30 | 2.41 |
| Geneformer-104M-ridge | k-shot | 16 | 1.094 [0.995, 1.203] | Holm p = 1 | 436.43 | 2.72 |
| ESM2-ridge | k-shot | 17 | 1.095 [0.986, 1.216] | Holm p = 1 | 410.77 | 1.91 |
| scGPT-PCA-ridge | k-shot | 18 | 1.103 [1.042, 1.167] | Holm p = 1 | 398.89 | 2.55 |
| scPRINT-ridge | k-shot | 19 | 1.108 [1.013, 1.212] | Holm p = 1 | 414.61 | 2.23 |
| SCimilarity-ridge | k-shot | 20 | 1.125 [1.024, 1.236] | Holm p = 1 | 505.31 | 2.41 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 1.140 [1.085, 1.199] | Holm p = 1 | 560.18 | 3.34 |
| AE-Linear | k-shot | 22 | 1.163 [1.113, 1.215] | Holm p = 1 | 542.74 | 3.41 |
| DeKegel-RF | k-shot | 23 | 1.215 [1.098, 1.344] | Holm p = 1 | 402.19 | 8.39 |
| GenePT-ridge | k-shot | 24 | 1.287 [1.217, 1.361] | Holm p = 1 | 425.59 | 1.92 |
| GenePert | k-shot | 25 | 1.350 [1.340, 1.361] | Holm p = 1 | 795.48 | 233.98 |
| GEARS-fitness | k-shot | 26 | 1.550 [1.476, 1.628] | Holm p = 1 | 835.38 | 18.81 |

#### Locked test, k = 0, high

4 labs, 31 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MID | 1 | 1.000 [1.000, 1.000] |  | 350.75 | 8.98 |
| NetProp | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| Opal-v1-API-K562 | 3 | 1.010 [1.000, 1.025] | Holm p = 1 | 836.21 | 28.92 |
| ADD | 4 | 1.011 [0.473, 1.610] | Holm p = 1 | 350.35 | 8.28 |
| NG-MC | 5 | 1.130 [0.602, 1.732] | Holm p = 1 | 487.06 | 22.77 |
| Geneformer-104M-ridge | 6 | 1.203 [0.809, 1.709] | Holm p = 1 | 528.39 | 18.08 |
| SCimilarity-ridge | 7 | 1.208 [0.779, 1.714] | Holm p = 1 | 598.80 | 14.34 |
| AE-Linear | 8 | 1.210 [0.752, 1.795] | Holm p = 1 | 635.81 | 19.78 |
| scGPT-PCA-ridge | 9 | 1.245 [0.900, 1.697] | Holm p = 1 | 491.12 | 18.83 |
| MIN | 10 | 1.273 [0.799, 2.128] | Holm p = 1 | 351.06 | 8.22 |
| Singles-ridge | 11 | 1.326 [1.039, 1.654] | Holm p = 1 | 387.49 | 8.94 |
| CellGemma-A-token (embedding baseline) | 12 | 1.344 [1.240, 1.467] | Holm p = 1 | 652.75 | 13.98 |
| scBIG-module-ridge | 13 | 1.370 [1.066, 1.791] | Holm p = 1 | 461.85 | 13.89 |
| GenePT-ridge | 14 | 1.683 [1.305, 2.359] | Holm p = 1 | 518.05 | 16.77 |
| ESM2-ridge | 15 | 1.707 [1.355, 2.447] | Holm p = 1 | 505.91 | 17.05 |
| scGPT-pancancer-ridge | 16 | 1.710 [1.454, 2.163] | Holm p = 1 | 508.79 | 17.48 |
| GenePert | 17 | 1.716 [1.167, 2.482] | Holm p = 1 | 887.64 | 249.22 |
| GeneCompass-ridge | 18 | 1.767 [1.470, 2.267] | Holm p = 1 | 509.44 | 18.20 |
| scPRINT-ridge | 19 | 1.783 [1.437, 2.505] | Holm p = 1 | 510.15 | 17.31 |
| scGPT-human-ridge | 20 | 1.809 [1.462, 2.525] | Holm p = 1 | 510.16 | 17.02 |
| Geneformer-v2-ridge | 21 | 1.853 [1.485, 2.587] | Holm p = 1 | 510.18 | 18.09 |
| UCE-33L-ridge | 22 | 1.860 [1.471, 2.603] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | 23 | 1.946 [1.479, 2.924] | Holm p = 1 | 510.18 | 17.17 |
| GEARS-fitness | 24 | 1.976 [1.037, 4.080] | Holm p = 1 | 925.56 | 42.97 |
| DeKegel-RF | 25 | 2.024 [1.167, 3.575] | Holm p = 1 | 495.46 | 114.06 |

#### Locked test, k = 0, low

4 labs, 31 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MID | 1 | 1.000 [1.000, 1.000] |  | 350.75 | 8.98 |
| NetProp | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| NG-MC | 3 | 1.050 [0.405, 1.803] | Holm p = 1 | 487.06 | 22.77 |
| Singles-ridge | 4 | 1.148 [0.792, 1.789] | Holm p = 1 | 387.49 | 8.94 |
| ADD | 5 | 1.175 [0.535, 1.881] | Holm p = 1 | 350.35 | 8.28 |
| scBIG-module-ridge | 6 | 1.206 [0.833, 1.949] | Holm p = 1 | 461.85 | 13.89 |
| AE-Linear | 7 | 1.228 [0.549, 2.061] | Holm p = 1 | 635.81 | 19.78 |
| Geneformer-104M-ridge | 8 | 1.259 [0.659, 1.982] | Holm p = 1 | 528.39 | 18.08 |
| scGPT-PCA-ridge | 9 | 1.264 [0.633, 2.054] | Holm p = 1 | 491.12 | 18.83 |
| SCimilarity-ridge | 10 | 1.281 [0.674, 1.979] | Holm p = 1 | 598.80 | 14.34 |
| CellGemma-A-token (embedding baseline) | 11 | 1.363 [0.991, 1.705] | Holm p = 1 | 652.75 | 13.98 |
| MIN | 12 | 1.398 [0.723, 2.858] | Holm p = 1 | 351.06 | 8.22 |
| GenePert | 13 | 1.484 [0.915, 2.605] | Holm p = 1 | 887.64 | 249.22 |
| ESM2-ridge | 14 | 1.529 [1.070, 2.178] | Holm p = 1 | 505.91 | 17.05 |
| scPRINT-ridge | 15 | 1.531 [1.143, 1.999] | Holm p = 1 | 510.15 | 17.31 |
| scGPT-pancancer-ridge | 16 | 1.577 [1.257, 2.015] | Holm p = 1 | 508.79 | 17.48 |
| Geneformer-v2-ridge | 17 | 1.583 [1.309, 1.945] | Holm p = 1 | 510.18 | 18.09 |
| GenePT-ridge | 18 | 1.605 [1.233, 2.058] | Holm p = 1 | 518.05 | 16.77 |
| scGPT-human-ridge | 19 | 1.627 [1.295, 2.166] | Holm p = 1 | 510.16 | 17.02 |
| DeKegel-RF | 20 | 1.631 [1.100, 2.878] | Holm p = 1 | 495.46 | 114.06 |
| GeneCompass-ridge | 21 | 1.640 [1.307, 2.174] | Holm p = 1 | 509.44 | 18.20 |
| UCE-33L-ridge | 22 | 1.642 [1.297, 2.162] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | 23 | 1.683 [1.305, 2.289] | Holm p = 1 | 510.18 | 17.17 |
| GEARS-fitness | 24 | 1.945 [1.195, 3.158] | Holm p = 1 | 925.56 | 42.97 |
| Opal-v1-API-K562 | 25 | 2.448 [1.099, 8.824] | Holm p = 1 | 836.21 | 28.92 |

#### Locked test, k = 0, mid

4 labs, 31 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| ADD | 1 | 0.949 [0.339, 1.688] |  | 350.35 | 8.28 |
| MID | 2 | 1.000 [1.000, 1.000] | Holm p = 1 | 350.75 | 8.98 |
| NetProp | 2 | 1.000 [1.000, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| NG-MC | 4 | 1.056 [0.489, 1.656] | Holm p = 1 | 487.06 | 22.77 |
| AE-Linear | 5 | 1.086 [0.482, 1.841] | Holm p = 1 | 635.81 | 19.78 |
| Geneformer-104M-ridge | 6 | 1.093 [0.516, 1.809] | Holm p = 1 | 528.39 | 18.08 |
| scGPT-PCA-ridge | 7 | 1.149 [0.612, 1.791] | Holm p = 1 | 491.12 | 18.83 |
| Singles-ridge | 8 | 1.166 [0.760, 1.723] | Holm p = 1 | 387.49 | 8.94 |
| SCimilarity-ridge | 9 | 1.168 [0.606, 1.812] | Holm p = 1 | 598.80 | 14.34 |
| CellGemma-A-token (embedding baseline) | 10 | 1.282 [0.980, 1.516] | Holm p = 1 | 652.75 | 13.98 |
| scBIG-module-ridge | 11 | 1.286 [0.827, 1.933] | Holm p = 1 | 461.85 | 13.89 |
| MIN | 12 | 1.322 [0.747, 2.523] | Holm p = 1 | 351.06 | 8.22 |
| scGPT-human-ridge | 13 | 1.472 [1.087, 1.948] | Holm p = 1 | 510.16 | 17.02 |
| scGPT-pancancer-ridge | 14 | 1.477 [1.075, 1.925] | Holm p = 1 | 508.79 | 17.48 |
| Geneformer-v2-ridge | 15 | 1.487 [1.144, 1.848] | Holm p = 1 | 510.18 | 18.09 |
| scPRINT-ridge | 16 | 1.499 [1.058, 2.029] | Holm p = 1 | 510.15 | 17.31 |
| ESM2-ridge | 17 | 1.517 [0.980, 2.340] | Holm p = 1 | 505.91 | 17.05 |
| UCE-33L-ridge | 18 | 1.552 [1.148, 2.072] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | 19 | 1.556 [1.151, 2.061] | Holm p = 1 | 510.18 | 17.17 |
| GeneCompass-ridge | 20 | 1.565 [1.168, 2.099] | Holm p = 1 | 509.44 | 18.20 |
| GenePT-ridge | 21 | 1.571 [1.003, 2.373] | Holm p = 1 | 518.05 | 16.77 |
| DeKegel-RF | 22 | 1.703 [1.195, 2.658] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | 23 | 1.719 [1.176, 2.622] | Holm p = 1 | 887.64 | 249.22 |
| Opal-v1-API-K562 | 24 | 1.847 [1.033, 5.423] | Holm p = 1 | 836.21 | 28.92 |
| GEARS-fitness | 25 | 2.103 [1.000, 4.443] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 0, unknown

4 labs, 31 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | ---: | ---: | --- | ---: | ---: |
| MID | 1 | 1.000 [1.000, 1.000] |  | 350.75 | 8.98 |
| NetProp | 1 | 1.000 [1.000, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| Opal-v1-API-K562 | 3 | 1.001 [1.000, 1.003] | Holm p = 1 | 836.21 | 28.92 |
| ADD | 4 | 1.155 [0.598, 1.690] | Holm p = 1 | 350.35 | 8.28 |
| NG-MC | 5 | 1.158 [0.604, 1.686] | Holm p = 1 | 487.06 | 22.77 |
| MIN | 6 | 1.259 [0.789, 2.146] | Holm p = 1 | 351.06 | 8.22 |
| scGPT-PCA-ridge | 7 | 1.369 [1.005, 1.731] | Holm p = 1 | 491.12 | 18.83 |
| AE-Linear | 8 | 1.381 [1.001, 1.726] | Holm p = 1 | 635.81 | 19.78 |
| Geneformer-104M-ridge | 9 | 1.455 [1.122, 1.834] | Holm p = 1 | 528.39 | 18.08 |
| SCimilarity-ridge | 10 | 1.456 [1.168, 1.745] | Holm p = 1 | 598.80 | 14.34 |
| Singles-ridge | 11 | 1.641 [1.156, 2.354] | Holm p = 1 | 387.49 | 8.94 |
| CellGemma-A-token (embedding baseline) | 12 | 1.692 [1.449, 2.036] | Holm p = 1 | 652.75 | 13.98 |
| scBIG-module-ridge | 13 | 1.774 [1.218, 2.625] | Holm p = 1 | 461.85 | 13.89 |
| DeKegel-RF | 14 | 1.993 [1.427, 2.915] | Holm p = 1 | 495.46 | 114.06 |
| GEARS-fitness | 15 | 2.012 [1.178, 4.270] | Holm p = 1 | 925.56 | 42.97 |
| GenePert | 16 | 2.051 [1.324, 3.235] | Holm p = 1 | 887.64 | 249.22 |
| GenePT-ridge | 17 | 2.095 [1.557, 3.438] | Holm p = 1 | 518.05 | 16.77 |
| ESM2-ridge | 18 | 2.098 [1.534, 3.426] | Holm p = 1 | 505.91 | 17.05 |
| scPRINT-ridge | 19 | 2.118 [1.537, 3.439] | Holm p = 1 | 510.15 | 17.31 |
| scGPT-pancancer-ridge | 20 | 2.129 [1.562, 3.421] | Holm p = 1 | 508.79 | 17.48 |
| scGPT-human-ridge | 21 | 2.152 [1.551, 3.538] | Holm p = 1 | 510.16 | 17.02 |
| Geneformer-v2-ridge | 22 | 2.203 [1.577, 3.649] | Holm p = 1 | 510.18 | 18.09 |
| GeneCompass-ridge | 23 | 2.236 [1.583, 3.773] | Holm p = 1 | 509.44 | 18.20 |
| UCE-33L-ridge | 24 | 2.252 [1.600, 3.755] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | 25 | 2.256 [1.592, 3.801] | Holm p = 1 | 510.18 | 17.17 |

#### Locked test, k = 5, high

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.643 [0.382, 1.086] |  | 350.35 | 8.28 |
| MID | k-shot | 2 | 0.707 [0.429, 1.089] | Holm p = 1 | 350.75 | 8.98 |
| Opal-v1-API-K562 | k-shot | 3 | 0.710 [0.429, 1.100] | Holm p = 1 | 836.21 | 28.92 |
| Singles-ridge | k-shot | 4 | 0.711 [0.409, 1.138] | Holm p = 1 | 387.49 | 8.94 |
| NG-MC | k-shot | 5 | 0.734 [0.430, 1.230] | Holm p = 1 | 487.06 | 22.77 |
| UCE-33L-ridge | k-shot | 6 | 0.742 [0.418, 1.161] | Holm p = 1 | 509.94 | 17.98 |
| Geneformer-v2-ridge | k-shot | 7 | 0.755 [0.411, 1.206] | Holm p = 1 | 510.18 | 18.09 |
| scFoundation-ridge | k-shot | 8 | 0.762 [0.426, 1.180] | Holm p = 1 | 510.18 | 17.17 |
| scBIG-module-ridge | k-shot | 9 | 0.770 [0.418, 1.275] | Holm p = 1 | 461.85 | 13.89 |
| scGPT-pancancer-ridge | k-shot | 10 | 0.773 [0.416, 1.252] | Holm p = 1 | 508.79 | 17.48 |
| GeneCompass-ridge | k-shot | 11 | 0.785 [0.419, 1.228] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-human-ridge | k-shot | 12 | 0.795 [0.412, 1.275] | Holm p = 1 | 510.16 | 17.02 |
| AE-Linear | k-shot | 13 | 0.813 [0.425, 1.354] | Holm p = 1 | 635.81 | 19.78 |
| SCimilarity-ridge | k-shot | 14 | 0.824 [0.438, 1.305] | Holm p = 1 | 598.80 | 14.34 |
| Geneformer-104M-ridge | k-shot | 15 | 0.827 [0.443, 1.268] | Holm p = 1 | 528.39 | 18.08 |
| MIN | k-shot | 16 | 0.855 [0.470, 1.281] | Holm p = 1 | 351.06 | 8.22 |
| scGPT-PCA-ridge | k-shot | 17 | 0.869 [0.453, 1.363] | Holm p = 1 | 491.12 | 18.83 |
| ESM2-ridge | k-shot | 18 | 0.872 [0.426, 1.376] | Holm p = 1 | 505.91 | 17.05 |
| scPRINT-ridge | k-shot | 19 | 0.878 [0.425, 1.397] | Holm p = 1 | 510.15 | 17.31 |
| CellGemma-A-token (embedding baseline) | k-shot | 20 | 0.882 [0.454, 1.424] | Holm p = 1 | 652.75 | 13.98 |
| GenePT-ridge | k-shot | 21 | 0.924 [0.444, 1.493] | Holm p = 1 | 518.05 | 16.77 |
| FS_LIN5_lam | k-shot | 22 | 0.959 [0.485, 1.462] | Holm p = 1 | 350.47 | 8.17 |
| NetProp | k-shot | 23 | 1.000 [1.000, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| GenePert | k-shot | 24 | 1.283 [0.594, 2.324] | Holm p = 1 | 887.64 | 249.22 |
| DeKegel-RF | k-shot | 25 | 1.291 [0.602, 2.320] | Holm p = 1 | 495.46 | 114.06 |
| GEARS-fitness | k-shot | 26 | 1.970 [0.892, 3.731] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 5, low

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| NG-MC | k-shot | 1 | 0.622 [0.342, 1.148] |  | 487.06 | 22.77 |
| ADD | k-shot | 2 | 0.632 [0.369, 1.118] | Holm p = 1 | 350.35 | 8.28 |
| MID | k-shot | 3 | 0.636 [0.381, 1.099] | Holm p = 1 | 350.75 | 8.98 |
| Singles-ridge | k-shot | 4 | 0.651 [0.379, 1.152] | Holm p = 1 | 387.49 | 8.94 |
| UCE-33L-ridge | k-shot | 5 | 0.678 [0.391, 1.184] | Holm p = 1 | 509.94 | 17.98 |
| Geneformer-v2-ridge | k-shot | 6 | 0.682 [0.388, 1.229] | Holm p = 1 | 510.18 | 18.09 |
| scFoundation-ridge | k-shot | 7 | 0.695 [0.390, 1.216] | Holm p = 1 | 510.18 | 17.17 |
| scGPT-human-ridge | k-shot | 8 | 0.716 [0.390, 1.287] | Holm p = 1 | 510.16 | 17.02 |
| GeneCompass-ridge | k-shot | 9 | 0.717 [0.388, 1.279] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-pancancer-ridge | k-shot | 10 | 0.724 [0.399, 1.319] | Holm p = 1 | 508.79 | 17.48 |
| scPRINT-ridge | k-shot | 11 | 0.742 [0.391, 1.351] | Holm p = 1 | 510.15 | 17.31 |
| scBIG-module-ridge | k-shot | 12 | 0.779 [0.388, 1.519] | Holm p = 1 | 461.85 | 13.89 |
| Geneformer-104M-ridge | k-shot | 13 | 0.786 [0.432, 1.330] | Holm p = 1 | 528.39 | 18.08 |
| AE-Linear | k-shot | 14 | 0.794 [0.430, 1.463] | Holm p = 1 | 635.81 | 19.78 |
| ESM2-ridge | k-shot | 15 | 0.798 [0.410, 1.445] | Holm p = 1 | 505.91 | 17.05 |
| MIN | k-shot | 16 | 0.811 [0.458, 1.352] | Holm p = 1 | 351.06 | 8.22 |
| SCimilarity-ridge | k-shot | 17 | 0.827 [0.446, 1.419] | Holm p = 1 | 598.80 | 14.34 |
| scGPT-PCA-ridge | k-shot | 17 | 0.827 [0.456, 1.435] | Holm p = 1 | 491.12 | 18.83 |
| CellGemma-A-token (embedding baseline) | k-shot | 19 | 0.852 [0.459, 1.545] | Holm p = 1 | 652.75 | 13.98 |
| GenePT-ridge | k-shot | 20 | 0.919 [0.443, 1.672] | Holm p = 1 | 518.05 | 16.77 |
| FS_LIN5_lam | k-shot | 21 | 0.936 [0.482, 1.624] | Holm p = 1 | 350.47 | 8.17 |
| NetProp | k-shot | 22 | 1.000 [1.000, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| DeKegel-RF | k-shot | 23 | 1.137 [0.557, 2.002] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 24 | 1.289 [0.583, 2.444] | Holm p = 1 | 887.64 | 249.22 |
| Opal-v1-API-K562 | k-shot | 25 | 1.621 [0.530, 6.344] | Holm p = 1 | 836.21 | 28.92 |
| GEARS-fitness | k-shot | 26 | 1.844 [0.873, 2.878] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 5, mid

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.567 [0.329, 0.991] |  | 350.35 | 8.28 |
| Singles-ridge | k-shot | 2 | 0.610 [0.379, 1.007] | Holm p = 1 | 387.49 | 8.94 |
| MID | k-shot | 3 | 0.625 [0.404, 1.005] | Holm p = 1 | 350.75 | 8.98 |
| scFoundation-ridge | k-shot | 3 | 0.625 [0.389, 1.031] | Holm p = 1 | 510.18 | 17.17 |
| UCE-33L-ridge | k-shot | 5 | 0.628 [0.395, 1.031] | Holm p = 1 | 509.94 | 17.98 |
| Geneformer-v2-ridge | k-shot | 6 | 0.642 [0.406, 1.072] | Holm p = 1 | 510.18 | 18.09 |
| NG-MC | k-shot | 7 | 0.647 [0.414, 1.075] | Holm p = 1 | 487.06 | 22.77 |
| scGPT-pancancer-ridge | k-shot | 8 | 0.663 [0.403, 1.122] | Holm p = 1 | 508.79 | 17.48 |
| scGPT-human-ridge | k-shot | 9 | 0.679 [0.416, 1.151] | Holm p = 1 | 510.16 | 17.02 |
| GeneCompass-ridge | k-shot | 10 | 0.701 [0.427, 1.170] | Holm p = 1 | 509.44 | 18.20 |
| AE-Linear | k-shot | 11 | 0.739 [0.453, 1.285] | Holm p = 1 | 635.81 | 19.78 |
| scPRINT-ridge | k-shot | 12 | 0.742 [0.438, 1.246] | Holm p = 1 | 510.15 | 17.31 |
| Geneformer-104M-ridge | k-shot | 13 | 0.749 [0.470, 1.199] | Holm p = 1 | 528.39 | 18.08 |
| ESM2-ridge | k-shot | 14 | 0.765 [0.444, 1.284] | Holm p = 1 | 505.91 | 17.05 |
| scBIG-module-ridge | k-shot | 15 | 0.767 [0.441, 1.348] | Holm p = 1 | 461.85 | 13.89 |
| CellGemma-A-token (embedding baseline) | k-shot | 16 | 0.787 [0.482, 1.316] | Holm p = 1 | 652.75 | 13.98 |
| MIN | k-shot | 17 | 0.794 [0.501, 1.228] | Holm p = 1 | 351.06 | 8.22 |
| SCimilarity-ridge | k-shot | 18 | 0.798 [0.472, 1.302] | Holm p = 1 | 598.80 | 14.34 |
| scGPT-PCA-ridge | k-shot | 19 | 0.813 [0.483, 1.355] | Holm p = 1 | 491.12 | 18.83 |
| GenePT-ridge | k-shot | 20 | 0.863 [0.476, 1.461] | Holm p = 1 | 518.05 | 16.77 |
| FS_LIN5_lam | k-shot | 21 | 0.892 [0.532, 1.481] | Holm p = 1 | 350.47 | 8.17 |
| NetProp | k-shot | 22 | 1.000 [0.999, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| DeKegel-RF | k-shot | 23 | 1.113 [0.573, 1.824] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 24 | 1.239 [0.596, 2.206] | Holm p = 1 | 887.64 | 249.22 |
| Opal-v1-API-K562 | k-shot | 25 | 1.283 [0.530, 3.867] | Holm p = 1 | 836.21 | 28.92 |
| GEARS-fitness | k-shot | 26 | 1.912 [0.950, 3.311] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 5, unknown

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.709 [0.390, 1.199] |  | 350.35 | 8.28 |
| NG-MC | k-shot | 2 | 0.724 [0.391, 1.240] | Holm p = 1 | 487.06 | 22.77 |
| MID | k-shot | 3 | 0.745 [0.398, 1.181] | Holm p = 1 | 350.75 | 8.98 |
| Opal-v1-API-K562 | k-shot | 4 | 0.747 [0.400, 1.183] | Holm p = 1 | 836.21 | 28.92 |
| Singles-ridge | k-shot | 5 | 0.780 [0.380, 1.257] | Holm p = 1 | 387.49 | 8.94 |
| UCE-33L-ridge | k-shot | 6 | 0.814 [0.393, 1.286] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | k-shot | 7 | 0.822 [0.396, 1.301] | Holm p = 1 | 510.18 | 17.17 |
| Geneformer-v2-ridge | k-shot | 8 | 0.842 [0.392, 1.329] | Holm p = 1 | 510.18 | 18.09 |
| scGPT-human-ridge | k-shot | 9 | 0.871 [0.398, 1.365] | Holm p = 1 | 510.16 | 17.02 |
| scGPT-pancancer-ridge | k-shot | 10 | 0.877 [0.398, 1.396] | Holm p = 1 | 508.79 | 17.48 |
| MIN | k-shot | 11 | 0.894 [0.444, 1.386] | Holm p = 1 | 351.06 | 8.22 |
| GeneCompass-ridge | k-shot | 12 | 0.908 [0.409, 1.421] | Holm p = 1 | 509.44 | 18.20 |
| AE-Linear | k-shot | 13 | 0.926 [0.412, 1.505] | Holm p = 1 | 635.81 | 19.78 |
| ESM2-ridge | k-shot | 14 | 0.955 [0.408, 1.529] | Holm p = 1 | 505.91 | 17.05 |
| Geneformer-104M-ridge | k-shot | 15 | 0.971 [0.442, 1.510] | Holm p = 1 | 528.39 | 18.08 |
| scGPT-PCA-ridge | k-shot | 15 | 0.971 [0.454, 1.520] | Holm p = 1 | 491.12 | 18.83 |
| scPRINT-ridge | k-shot | 17 | 0.974 [0.425, 1.551] | Holm p = 1 | 510.15 | 17.31 |
| SCimilarity-ridge | k-shot | 18 | 0.978 [0.449, 1.582] | Holm p = 1 | 598.80 | 14.34 |
| scBIG-module-ridge | k-shot | 19 | 0.980 [0.420, 1.619] | Holm p = 1 | 461.85 | 13.89 |
| FS_LIN5_lam | k-shot | 20 | 0.989 [0.448, 1.587] | Holm p = 1 | 350.47 | 8.17 |
| NetProp | k-shot | 21 | 1.000 [1.000, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 1.056 [0.488, 1.740] | Holm p = 1 | 652.75 | 13.98 |
| GenePT-ridge | k-shot | 23 | 1.079 [0.457, 1.755] | Holm p = 1 | 518.05 | 16.77 |
| DeKegel-RF | k-shot | 24 | 1.320 [0.528, 2.220] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 25 | 1.423 [0.557, 2.780] | Holm p = 1 | 887.64 | 249.22 |
| GEARS-fitness | k-shot | 26 | 2.067 [0.845, 4.473] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 10, high

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.580 [0.362, 0.925] |  | 350.35 | 8.28 |
| Singles-ridge | k-shot | 2 | 0.598 [0.378, 0.941] | Holm p = 1 | 387.49 | 8.94 |
| MID | k-shot | 3 | 0.612 [0.400, 0.930] | Holm p = 1 | 350.75 | 8.98 |
| Opal-v1-API-K562 | k-shot | 4 | 0.615 [0.399, 0.940] | Holm p = 1 | 836.21 | 28.92 |
| UCE-33L-ridge | k-shot | 5 | 0.623 [0.404, 0.956] | Holm p = 1 | 509.94 | 17.98 |
| Geneformer-v2-ridge | k-shot | 6 | 0.627 [0.394, 0.996] | Holm p = 1 | 510.18 | 18.09 |
| scFoundation-ridge | k-shot | 7 | 0.641 [0.421, 0.964] | Holm p = 1 | 510.18 | 17.17 |
| GeneCompass-ridge | k-shot | 8 | 0.652 [0.414, 0.998] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-pancancer-ridge | k-shot | 9 | 0.655 [0.409, 1.019] | Holm p = 1 | 508.79 | 17.48 |
| NG-MC | k-shot | 10 | 0.674 [0.422, 1.070] | Holm p = 1 | 487.06 | 22.77 |
| MIN | k-shot | 11 | 0.680 [0.426, 0.980] | Holm p = 1 | 351.06 | 8.22 |
| scBIG-module-ridge | k-shot | 11 | 0.680 [0.436, 1.055] | Holm p = 1 | 461.85 | 13.89 |
| scGPT-human-ridge | k-shot | 13 | 0.683 [0.408, 1.037] | Holm p = 1 | 510.16 | 17.02 |
| AE-Linear | k-shot | 14 | 0.714 [0.419, 1.101] | Holm p = 1 | 635.81 | 19.78 |
| FS_LIN5_lam | k-shot | 15 | 0.719 [0.424, 1.023] | Holm p = 1 | 350.47 | 8.17 |
| Geneformer-104M-ridge | k-shot | 16 | 0.733 [0.443, 1.070] | Holm p = 1 | 528.39 | 18.08 |
| scPRINT-ridge | k-shot | 17 | 0.735 [0.406, 1.111] | Holm p = 1 | 510.15 | 17.31 |
| SCimilarity-ridge | k-shot | 18 | 0.748 [0.422, 1.116] | Holm p = 1 | 598.80 | 14.34 |
| ESM2-ridge | k-shot | 19 | 0.754 [0.428, 1.100] | Holm p = 1 | 505.91 | 17.05 |
| scGPT-PCA-ridge | k-shot | 20 | 0.763 [0.438, 1.145] | Holm p = 1 | 491.12 | 18.83 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.781 [0.430, 1.224] | Holm p = 1 | 652.75 | 13.98 |
| GenePT-ridge | k-shot | 22 | 0.786 [0.426, 1.181] | Holm p = 1 | 518.05 | 16.77 |
| NetProp | k-shot | 23 | 0.999 [0.999, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| GenePert | k-shot | 24 | 1.101 [0.563, 1.861] | Holm p = 1 | 887.64 | 249.22 |
| DeKegel-RF | k-shot | 25 | 1.196 [0.569, 2.171] | Holm p = 1 | 495.46 | 114.06 |
| GEARS-fitness | k-shot | 26 | 1.804 [0.834, 3.474] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 10, low

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| Singles-ridge | k-shot | 1 | 0.595 [0.377, 0.960] |  | 387.49 | 8.94 |
| NG-MC | k-shot | 2 | 0.600 [0.366, 0.996] | Holm p = 1 | 487.06 | 22.77 |
| MID | k-shot | 3 | 0.611 [0.404, 0.974] | Holm p = 1 | 350.75 | 8.98 |
| ADD | k-shot | 4 | 0.612 [0.404, 0.972] | Holm p = 1 | 350.35 | 8.28 |
| scFoundation-ridge | k-shot | 5 | 0.615 [0.394, 0.991] | Holm p = 1 | 510.18 | 17.17 |
| UCE-33L-ridge | k-shot | 6 | 0.618 [0.398, 0.993] | Holm p = 1 | 509.94 | 17.98 |
| GeneCompass-ridge | k-shot | 7 | 0.639 [0.403, 1.052] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-pancancer-ridge | k-shot | 8 | 0.642 [0.392, 1.086] | Holm p = 1 | 508.79 | 17.48 |
| scGPT-human-ridge | k-shot | 9 | 0.644 [0.403, 1.063] | Holm p = 1 | 510.16 | 17.02 |
| Geneformer-v2-ridge | k-shot | 10 | 0.648 [0.410, 1.053] | Holm p = 1 | 510.18 | 18.09 |
| scPRINT-ridge | k-shot | 11 | 0.692 [0.394, 1.170] | Holm p = 1 | 510.15 | 17.31 |
| Geneformer-104M-ridge | k-shot | 12 | 0.705 [0.448, 1.114] | Holm p = 1 | 528.39 | 18.08 |
| MIN | k-shot | 13 | 0.712 [0.442, 1.116] | Holm p = 1 | 351.06 | 8.22 |
| ESM2-ridge | k-shot | 14 | 0.722 [0.440, 1.179] | Holm p = 1 | 505.91 | 17.05 |
| scBIG-module-ridge | k-shot | 14 | 0.722 [0.427, 1.296] | Holm p = 1 | 461.85 | 13.89 |
| FS_LIN5_lam | k-shot | 16 | 0.738 [0.439, 1.138] | Holm p = 1 | 350.47 | 8.17 |
| AE-Linear | k-shot | 17 | 0.748 [0.447, 1.249] | Holm p = 1 | 635.81 | 19.78 |
| scGPT-PCA-ridge | k-shot | 17 | 0.748 [0.463, 1.211] | Holm p = 1 | 491.12 | 18.83 |
| SCimilarity-ridge | k-shot | 19 | 0.754 [0.445, 1.212] | Holm p = 1 | 598.80 | 14.34 |
| CellGemma-A-token (embedding baseline) | k-shot | 20 | 0.806 [0.464, 1.378] | Holm p = 1 | 652.75 | 13.98 |
| GenePT-ridge | k-shot | 21 | 0.856 [0.466, 1.423] | Holm p = 1 | 518.05 | 16.77 |
| NetProp | k-shot | 22 | 0.999 [0.999, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| DeKegel-RF | k-shot | 23 | 1.146 [0.623, 1.902] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 24 | 1.167 [0.604, 1.978] | Holm p = 1 | 887.64 | 249.22 |
| Opal-v1-API-K562 | k-shot | 25 | 1.445 [0.492, 5.450] | Holm p = 1 | 836.21 | 28.92 |
| GEARS-fitness | k-shot | 26 | 1.759 [0.821, 3.010] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 10, mid

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.542 [0.346, 0.879] |  | 350.35 | 8.28 |
| Singles-ridge | k-shot | 2 | 0.543 [0.347, 0.877] | Holm p = 1 | 387.49 | 8.94 |
| scFoundation-ridge | k-shot | 3 | 0.557 [0.360, 0.883] | Holm p = 1 | 510.18 | 17.17 |
| UCE-33L-ridge | k-shot | 4 | 0.558 [0.359, 0.890] | Holm p = 1 | 509.94 | 17.98 |
| MID | k-shot | 5 | 0.577 [0.391, 0.883] | Holm p = 1 | 350.75 | 8.98 |
| Geneformer-v2-ridge | k-shot | 6 | 0.583 [0.385, 0.904] | Holm p = 1 | 510.18 | 18.09 |
| scGPT-pancancer-ridge | k-shot | 7 | 0.584 [0.363, 0.941] | Holm p = 1 | 508.79 | 17.48 |
| NG-MC | k-shot | 8 | 0.594 [0.397, 0.922] | Holm p = 1 | 487.06 | 22.77 |
| GeneCompass-ridge | k-shot | 9 | 0.612 [0.405, 0.941] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-human-ridge | k-shot | 10 | 0.615 [0.407, 0.954] | Holm p = 1 | 510.16 | 17.02 |
| MIN | k-shot | 11 | 0.671 [0.472, 0.996] | Holm p = 1 | 351.06 | 8.22 |
| scPRINT-ridge | k-shot | 12 | 0.672 [0.441, 1.046] | Holm p = 1 | 510.15 | 17.31 |
| Geneformer-104M-ridge | k-shot | 13 | 0.676 [0.473, 1.007] | Holm p = 1 | 528.39 | 18.08 |
| AE-Linear | k-shot | 14 | 0.686 [0.473, 1.076] | Holm p = 1 | 635.81 | 19.78 |
| ESM2-ridge | k-shot | 15 | 0.695 [0.480, 1.051] | Holm p = 1 | 505.91 | 17.05 |
| FS_LIN5_lam | k-shot | 15 | 0.695 [0.473, 1.021] | Holm p = 1 | 350.47 | 8.17 |
| scBIG-module-ridge | k-shot | 17 | 0.705 [0.484, 1.132] | Holm p = 1 | 461.85 | 13.89 |
| CellGemma-A-token (embedding baseline) | k-shot | 18 | 0.706 [0.475, 1.117] | Holm p = 1 | 652.75 | 13.98 |
| scGPT-PCA-ridge | k-shot | 19 | 0.725 [0.494, 1.136] | Holm p = 1 | 491.12 | 18.83 |
| SCimilarity-ridge | k-shot | 20 | 0.740 [0.476, 1.127] | Holm p = 1 | 598.80 | 14.34 |
| GenePT-ridge | k-shot | 21 | 0.798 [0.500, 1.221] | Holm p = 1 | 518.05 | 16.77 |
| NetProp | k-shot | 22 | 0.999 [0.999, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| DeKegel-RF | k-shot | 23 | 1.095 [0.605, 1.639] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 24 | 1.103 [0.615, 1.759] | Holm p = 1 | 887.64 | 249.22 |
| Opal-v1-API-K562 | k-shot | 25 | 1.166 [0.514, 3.325] | Holm p = 1 | 836.21 | 28.92 |
| GEARS-fitness | k-shot | 26 | 1.803 [0.908, 3.275] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 10, unknown

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.640 [0.398, 1.017] |  | 350.35 | 8.28 |
| MID | k-shot | 2 | 0.646 [0.399, 1.010] | Holm p = 1 | 350.75 | 8.98 |
| Opal-v1-API-K562 | k-shot | 3 | 0.649 [0.401, 1.014] | Holm p = 1 | 836.21 | 28.92 |
| Singles-ridge | k-shot | 4 | 0.651 [0.391, 1.038] | Holm p = 1 | 387.49 | 8.94 |
| NG-MC | k-shot | 5 | 0.660 [0.403, 1.070] | Holm p = 1 | 487.06 | 22.77 |
| UCE-33L-ridge | k-shot | 6 | 0.673 [0.395, 1.060] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | k-shot | 7 | 0.683 [0.395, 1.064] | Holm p = 1 | 510.18 | 17.17 |
| MIN | k-shot | 8 | 0.703 [0.404, 1.047] | Holm p = 1 | 351.06 | 8.22 |
| Geneformer-v2-ridge | k-shot | 9 | 0.708 [0.399, 1.094] | Holm p = 1 | 510.18 | 18.09 |
| scGPT-pancancer-ridge | k-shot | 10 | 0.728 [0.388, 1.129] | Holm p = 1 | 508.79 | 17.48 |
| GeneCompass-ridge | k-shot | 11 | 0.742 [0.399, 1.104] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-human-ridge | k-shot | 11 | 0.742 [0.392, 1.112] | Holm p = 1 | 510.16 | 17.02 |
| FS_LIN5_lam | k-shot | 13 | 0.743 [0.398, 1.088] | Holm p = 1 | 350.47 | 8.17 |
| scPRINT-ridge | k-shot | 14 | 0.805 [0.396, 1.209] | Holm p = 1 | 510.15 | 17.31 |
| ESM2-ridge | k-shot | 15 | 0.820 [0.413, 1.221] | Holm p = 1 | 505.91 | 17.05 |
| AE-Linear | k-shot | 16 | 0.827 [0.418, 1.253] | Holm p = 1 | 635.81 | 19.78 |
| scGPT-PCA-ridge | k-shot | 17 | 0.847 [0.428, 1.260] | Holm p = 1 | 491.12 | 18.83 |
| Geneformer-104M-ridge | k-shot | 18 | 0.865 [0.440, 1.258] | Holm p = 1 | 528.39 | 18.08 |
| scBIG-module-ridge | k-shot | 19 | 0.871 [0.433, 1.322] | Holm p = 1 | 461.85 | 13.89 |
| SCimilarity-ridge | k-shot | 20 | 0.873 [0.428, 1.376] | Holm p = 1 | 598.80 | 14.34 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.921 [0.460, 1.448] | Holm p = 1 | 652.75 | 13.98 |
| GenePT-ridge | k-shot | 22 | 0.925 [0.444, 1.395] | Holm p = 1 | 518.05 | 16.77 |
| NetProp | k-shot | 23 | 1.000 [0.999, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| DeKegel-RF | k-shot | 24 | 1.240 [0.529, 2.024] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 25 | 1.266 [0.548, 2.341] | Holm p = 1 | 887.64 | 249.22 |
| GEARS-fitness | k-shot | 26 | 1.843 [0.727, 4.135] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 20, high

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.493 [0.296, 0.818] |  | 350.35 | 8.28 |
| Singles-ridge | k-shot | 1 | 0.493 [0.295, 0.821] | Holm p = 1 | 387.49 | 8.94 |
| MID | k-shot | 3 | 0.503 [0.308, 0.821] | Holm p = 1 | 350.75 | 8.98 |
| Opal-v1-API-K562 | k-shot | 4 | 0.507 [0.307, 0.832] | Holm p = 1 | 836.21 | 28.92 |
| Geneformer-v2-ridge | k-shot | 5 | 0.514 [0.307, 0.856] | Holm p = 1 | 510.18 | 18.09 |
| UCE-33L-ridge | k-shot | 6 | 0.518 [0.313, 0.829] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | k-shot | 6 | 0.518 [0.318, 0.832] | Holm p = 1 | 510.18 | 17.17 |
| FS_LIN5_lam | k-shot | 8 | 0.525 [0.313, 0.837] | Holm p = 1 | 350.47 | 8.17 |
| MIN | k-shot | 9 | 0.529 [0.314, 0.829] | Holm p = 1 | 351.06 | 8.22 |
| GeneCompass-ridge | k-shot | 10 | 0.552 [0.310, 0.867] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-human-ridge | k-shot | 11 | 0.557 [0.307, 0.908] | Holm p = 1 | 510.16 | 17.02 |
| scBIG-module-ridge | k-shot | 12 | 0.558 [0.329, 0.901] | Holm p = 1 | 461.85 | 13.89 |
| scGPT-pancancer-ridge | k-shot | 13 | 0.569 [0.312, 0.904] | Holm p = 1 | 508.79 | 17.48 |
| NG-MC | k-shot | 14 | 0.578 [0.329, 0.947] | Holm p = 1 | 487.06 | 22.77 |
| scPRINT-ridge | k-shot | 15 | 0.595 [0.308, 0.965] | Holm p = 1 | 510.15 | 17.31 |
| AE-Linear | k-shot | 16 | 0.601 [0.320, 0.966] | Holm p = 1 | 635.81 | 19.78 |
| Geneformer-104M-ridge | k-shot | 17 | 0.633 [0.329, 0.974] | Holm p = 1 | 528.39 | 18.08 |
| ESM2-ridge | k-shot | 18 | 0.640 [0.320, 0.981] | Holm p = 1 | 505.91 | 17.05 |
| SCimilarity-ridge | k-shot | 18 | 0.640 [0.324, 1.008] | Holm p = 1 | 598.80 | 14.34 |
| GenePT-ridge | k-shot | 20 | 0.653 [0.319, 1.037] | Holm p = 1 | 518.05 | 16.77 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.657 [0.327, 1.075] | Holm p = 1 | 652.75 | 13.98 |
| scGPT-PCA-ridge | k-shot | 22 | 0.664 [0.343, 1.041] | Holm p = 1 | 491.12 | 18.83 |
| GenePert | k-shot | 23 | 0.921 [0.432, 1.628] | Holm p = 1 | 887.64 | 249.22 |
| DeKegel-RF | k-shot | 24 | 0.999 [0.435, 1.955] | Holm p = 1 | 495.46 | 114.06 |
| NetProp | k-shot | 24 | 0.999 [0.998, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| GEARS-fitness | k-shot | 26 | 1.460 [0.629, 2.882] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 20, low

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MID | k-shot | 1 | 0.488 [0.266, 0.874] |  | 350.75 | 8.98 |
| MIN | k-shot | 2 | 0.494 [0.267, 0.889] | Holm p = 1 | 351.06 | 8.22 |
| NG-MC | k-shot | 3 | 0.500 [0.273, 0.912] | Holm p = 1 | 487.06 | 22.77 |
| FS_LIN5_lam | k-shot | 4 | 0.501 [0.264, 0.907] | Holm p = 1 | 350.47 | 8.17 |
| ADD | k-shot | 5 | 0.513 [0.265, 0.912] | Holm p = 1 | 350.35 | 8.28 |
| Singles-ridge | k-shot | 5 | 0.513 [0.264, 0.915] | Holm p = 1 | 387.49 | 8.94 |
| UCE-33L-ridge | k-shot | 7 | 0.524 [0.267, 0.934] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | k-shot | 8 | 0.527 [0.267, 0.933] | Holm p = 1 | 510.18 | 17.17 |
| Geneformer-v2-ridge | k-shot | 9 | 0.543 [0.268, 0.981] | Holm p = 1 | 510.18 | 18.09 |
| scGPT-human-ridge | k-shot | 10 | 0.547 [0.266, 1.001] | Holm p = 1 | 510.16 | 17.02 |
| scPRINT-ridge | k-shot | 11 | 0.548 [0.265, 1.016] | Holm p = 1 | 510.15 | 17.31 |
| GeneCompass-ridge | k-shot | 12 | 0.551 [0.265, 0.995] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-pancancer-ridge | k-shot | 13 | 0.580 [0.274, 1.060] | Holm p = 1 | 508.79 | 17.48 |
| SCimilarity-ridge | k-shot | 14 | 0.597 [0.290, 1.074] | Holm p = 1 | 598.80 | 14.34 |
| ESM2-ridge | k-shot | 15 | 0.601 [0.285, 1.072] | Holm p = 1 | 505.91 | 17.05 |
| Geneformer-104M-ridge | k-shot | 16 | 0.608 [0.287, 1.062] | Holm p = 1 | 528.39 | 18.08 |
| scBIG-module-ridge | k-shot | 17 | 0.623 [0.291, 1.194] | Holm p = 1 | 461.85 | 13.89 |
| AE-Linear | k-shot | 18 | 0.634 [0.293, 1.152] | Holm p = 1 | 635.81 | 19.78 |
| scGPT-PCA-ridge | k-shot | 19 | 0.651 [0.317, 1.143] | Holm p = 1 | 491.12 | 18.83 |
| CellGemma-A-token (embedding baseline) | k-shot | 20 | 0.652 [0.301, 1.219] | Holm p = 1 | 652.75 | 13.98 |
| GenePT-ridge | k-shot | 21 | 0.706 [0.306, 1.289] | Holm p = 1 | 518.05 | 16.77 |
| DeKegel-RF | k-shot | 22 | 0.896 [0.415, 1.616] | Holm p = 1 | 495.46 | 114.06 |
| NetProp | k-shot | 23 | 0.999 [0.998, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| GenePert | k-shot | 24 | 1.053 [0.478, 2.094] | Holm p = 1 | 887.64 | 249.22 |
| Opal-v1-API-K562 | k-shot | 25 | 1.220 [0.402, 4.564] | Holm p = 1 | 836.21 | 28.92 |
| GEARS-fitness | k-shot | 26 | 1.349 [0.597, 2.223] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 20, mid

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| MID | k-shot | 1 | 0.453 [0.271, 0.755] |  | 350.75 | 8.98 |
| Singles-ridge | k-shot | 2 | 0.463 [0.283, 0.759] | Holm p = 1 | 387.49 | 8.94 |
| ADD | k-shot | 2 | 0.463 [0.284, 0.758] | Holm p = 1 | 350.35 | 8.28 |
| UCE-33L-ridge | k-shot | 4 | 0.468 [0.286, 0.770] | Holm p = 1 | 509.94 | 17.98 |
| MIN | k-shot | 5 | 0.471 [0.291, 0.771] | Holm p = 1 | 351.06 | 8.22 |
| FS_LIN5_lam | k-shot | 5 | 0.471 [0.292, 0.773] | Holm p = 1 | 350.47 | 8.17 |
| scFoundation-ridge | k-shot | 7 | 0.474 [0.295, 0.771] | Holm p = 1 | 510.18 | 17.17 |
| Geneformer-v2-ridge | k-shot | 8 | 0.493 [0.307, 0.818] | Holm p = 1 | 510.18 | 18.09 |
| NG-MC | k-shot | 9 | 0.494 [0.307, 0.823] | Holm p = 1 | 487.06 | 22.77 |
| GeneCompass-ridge | k-shot | 10 | 0.514 [0.318, 0.848] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-pancancer-ridge | k-shot | 11 | 0.524 [0.315, 0.877] | Holm p = 1 | 508.79 | 17.48 |
| scGPT-human-ridge | k-shot | 12 | 0.525 [0.310, 0.884] | Holm p = 1 | 510.16 | 17.02 |
| scPRINT-ridge | k-shot | 13 | 0.531 [0.318, 0.891] | Holm p = 1 | 510.15 | 17.31 |
| AE-Linear | k-shot | 14 | 0.571 [0.335, 0.962] | Holm p = 1 | 635.81 | 19.78 |
| ESM2-ridge | k-shot | 15 | 0.576 [0.325, 0.943] | Holm p = 1 | 505.91 | 17.05 |
| SCimilarity-ridge | k-shot | 16 | 0.594 [0.329, 0.986] | Holm p = 1 | 598.80 | 14.34 |
| Geneformer-104M-ridge | k-shot | 17 | 0.600 [0.332, 0.959] | Holm p = 1 | 528.39 | 18.08 |
| CellGemma-A-token (embedding baseline) | k-shot | 18 | 0.601 [0.334, 1.020] | Holm p = 1 | 652.75 | 13.98 |
| scBIG-module-ridge | k-shot | 19 | 0.604 [0.344, 1.029] | Holm p = 1 | 461.85 | 13.89 |
| scGPT-PCA-ridge | k-shot | 20 | 0.633 [0.350, 1.057] | Holm p = 1 | 491.12 | 18.83 |
| GenePT-ridge | k-shot | 21 | 0.644 [0.338, 1.069] | Holm p = 1 | 518.05 | 16.77 |
| DeKegel-RF | k-shot | 22 | 0.889 [0.414, 1.431] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 23 | 0.942 [0.453, 1.628] | Holm p = 1 | 887.64 | 249.22 |
| Opal-v1-API-K562 | k-shot | 24 | 0.947 [0.388, 2.773] | Holm p = 1 | 836.21 | 28.92 |
| NetProp | k-shot | 25 | 0.999 [0.998, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| GEARS-fitness | k-shot | 26 | 1.392 [0.659, 2.424] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 20, unknown

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| Singles-ridge | k-shot | 1 | 0.524 [0.269, 0.893] |  | 387.49 | 8.94 |
| ADD | k-shot | 2 | 0.527 [0.270, 0.890] | Holm p = 1 | 350.35 | 8.28 |
| MID | k-shot | 3 | 0.529 [0.269, 0.884] | Holm p = 1 | 350.75 | 8.98 |
| Opal-v1-API-K562 | k-shot | 4 | 0.531 [0.272, 0.887] | Holm p = 1 | 836.21 | 28.92 |
| FS_LIN5_lam | k-shot | 5 | 0.534 [0.269, 0.896] | Holm p = 1 | 350.47 | 8.17 |
| UCE-33L-ridge | k-shot | 6 | 0.540 [0.270, 0.908] | Holm p = 1 | 509.94 | 17.98 |
| NG-MC | k-shot | 7 | 0.543 [0.276, 0.929] | Holm p = 1 | 487.06 | 22.77 |
| MIN | k-shot | 8 | 0.545 [0.269, 0.888] | Holm p = 1 | 351.06 | 8.22 |
| scFoundation-ridge | k-shot | 9 | 0.550 [0.276, 0.900] | Holm p = 1 | 510.18 | 17.17 |
| Geneformer-v2-ridge | k-shot | 10 | 0.564 [0.271, 0.928] | Holm p = 1 | 510.18 | 18.09 |
| scGPT-human-ridge | k-shot | 11 | 0.588 [0.270, 0.960] | Holm p = 1 | 510.16 | 17.02 |
| GeneCompass-ridge | k-shot | 11 | 0.588 [0.274, 0.949] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-pancancer-ridge | k-shot | 13 | 0.609 [0.273, 0.988] | Holm p = 1 | 508.79 | 17.48 |
| scPRINT-ridge | k-shot | 14 | 0.640 [0.279, 1.040] | Holm p = 1 | 510.15 | 17.31 |
| ESM2-ridge | k-shot | 15 | 0.658 [0.277, 1.064] | Holm p = 1 | 505.91 | 17.05 |
| AE-Linear | k-shot | 16 | 0.682 [0.297, 1.110] | Holm p = 1 | 635.81 | 19.78 |
| scBIG-module-ridge | k-shot | 17 | 0.697 [0.304, 1.148] | Holm p = 1 | 461.85 | 13.89 |
| SCimilarity-ridge | k-shot | 18 | 0.701 [0.295, 1.189] | Holm p = 1 | 598.80 | 14.34 |
| scGPT-PCA-ridge | k-shot | 19 | 0.703 [0.311, 1.135] | Holm p = 1 | 491.12 | 18.83 |
| Geneformer-104M-ridge | k-shot | 20 | 0.711 [0.299, 1.181] | Holm p = 1 | 528.39 | 18.08 |
| GenePT-ridge | k-shot | 21 | 0.739 [0.304, 1.245] | Holm p = 1 | 518.05 | 16.77 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 0.755 [0.324, 1.312] | Holm p = 1 | 652.75 | 13.98 |
| DeKegel-RF | k-shot | 23 | 0.972 [0.356, 1.715] | Holm p = 1 | 495.46 | 114.06 |
| NetProp | k-shot | 24 | 0.999 [0.999, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| GenePert | k-shot | 25 | 1.057 [0.388, 2.212] | Holm p = 1 | 887.64 | 249.22 |
| GEARS-fitness | k-shot | 26 | 1.470 [0.536, 3.456] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 50, high

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.446 [0.274, 0.720] |  | 350.35 | 8.28 |
| Singles-ridge | k-shot | 2 | 0.447 [0.275, 0.721] | Holm p = 1 | 387.49 | 8.94 |
| MID | k-shot | 3 | 0.451 [0.280, 0.723] | Holm p = 1 | 350.75 | 8.98 |
| Opal-v1-API-K562 | k-shot | 4 | 0.455 [0.280, 0.736] | Holm p = 1 | 836.21 | 28.92 |
| MIN | k-shot | 5 | 0.459 [0.281, 0.726] | Holm p = 1 | 351.06 | 8.22 |
| FS_LIN5_lam | k-shot | 5 | 0.459 [0.281, 0.727] | Holm p = 1 | 350.47 | 8.17 |
| UCE-33L-ridge | k-shot | 7 | 0.468 [0.280, 0.731] | Holm p = 1 | 509.94 | 17.98 |
| Geneformer-v2-ridge | k-shot | 7 | 0.468 [0.278, 0.754] | Holm p = 1 | 510.18 | 18.09 |
| scFoundation-ridge | k-shot | 9 | 0.479 [0.282, 0.738] | Holm p = 1 | 510.18 | 17.17 |
| scBIG-module-ridge | k-shot | 10 | 0.488 [0.290, 0.801] | Holm p = 1 | 461.85 | 13.89 |
| GeneCompass-ridge | k-shot | 11 | 0.489 [0.279, 0.770] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-pancancer-ridge | k-shot | 12 | 0.502 [0.280, 0.801] | Holm p = 1 | 508.79 | 17.48 |
| scGPT-human-ridge | k-shot | 13 | 0.507 [0.275, 0.821] | Holm p = 1 | 510.16 | 17.02 |
| NG-MC | k-shot | 14 | 0.527 [0.295, 0.856] | Holm p = 1 | 487.06 | 22.77 |
| AE-Linear | k-shot | 15 | 0.542 [0.285, 0.879] | Holm p = 1 | 635.81 | 19.78 |
| scPRINT-ridge | k-shot | 16 | 0.549 [0.280, 0.877] | Holm p = 1 | 510.15 | 17.31 |
| Geneformer-104M-ridge | k-shot | 17 | 0.557 [0.292, 0.863] | Holm p = 1 | 528.39 | 18.08 |
| SCimilarity-ridge | k-shot | 18 | 0.559 [0.287, 0.893] | Holm p = 1 | 598.80 | 14.34 |
| GenePT-ridge | k-shot | 19 | 0.573 [0.283, 0.925] | Holm p = 1 | 518.05 | 16.77 |
| ESM2-ridge | k-shot | 20 | 0.578 [0.293, 0.886] | Holm p = 1 | 505.91 | 17.05 |
| CellGemma-A-token (embedding baseline) | k-shot | 21 | 0.579 [0.292, 0.951] | Holm p = 1 | 652.75 | 13.98 |
| scGPT-PCA-ridge | k-shot | 22 | 0.587 [0.303, 0.924] | Holm p = 1 | 491.12 | 18.83 |
| GenePert | k-shot | 23 | 0.825 [0.387, 1.480] | Holm p = 1 | 887.64 | 249.22 |
| DeKegel-RF | k-shot | 24 | 0.902 [0.389, 1.806] | Holm p = 1 | 495.46 | 114.06 |
| NetProp | k-shot | 25 | 0.997 [0.995, 0.999] | Holm p = 1 | 364.56 | 104.00 |
| GEARS-fitness | k-shot | 26 | 1.334 [0.597, 2.546] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 50, low

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.426 [0.215, 0.781] |  | 350.35 | 8.28 |
| Singles-ridge | k-shot | 2 | 0.430 [0.214, 0.784] | Holm p = 1 | 387.49 | 8.94 |
| MID | k-shot | 2 | 0.430 [0.215, 0.787] | Holm p = 1 | 350.75 | 8.98 |
| MIN | k-shot | 4 | 0.437 [0.215, 0.802] | Holm p = 1 | 351.06 | 8.22 |
| UCE-33L-ridge | k-shot | 5 | 0.439 [0.218, 0.802] | Holm p = 1 | 509.94 | 17.98 |
| scFoundation-ridge | k-shot | 6 | 0.440 [0.212, 0.808] | Holm p = 1 | 510.18 | 17.17 |
| FS_LIN5_lam | k-shot | 7 | 0.443 [0.214, 0.817] | Holm p = 1 | 350.47 | 8.17 |
| GeneCompass-ridge | k-shot | 8 | 0.446 [0.215, 0.836] | Holm p = 1 | 509.44 | 18.20 |
| NG-MC | k-shot | 9 | 0.448 [0.217, 0.857] | Holm p = 1 | 487.06 | 22.77 |
| Geneformer-v2-ridge | k-shot | 10 | 0.452 [0.221, 0.840] | Holm p = 1 | 510.18 | 18.09 |
| scGPT-human-ridge | k-shot | 11 | 0.464 [0.219, 0.877] | Holm p = 1 | 510.16 | 17.02 |
| scGPT-pancancer-ridge | k-shot | 12 | 0.473 [0.223, 0.893] | Holm p = 1 | 508.79 | 17.48 |
| scPRINT-ridge | k-shot | 13 | 0.476 [0.220, 0.899] | Holm p = 1 | 510.15 | 17.31 |
| Geneformer-104M-ridge | k-shot | 14 | 0.494 [0.228, 0.903] | Holm p = 1 | 528.39 | 18.08 |
| scBIG-module-ridge | k-shot | 15 | 0.513 [0.222, 1.057] | Holm p = 1 | 461.85 | 13.89 |
| SCimilarity-ridge | k-shot | 16 | 0.514 [0.234, 0.953] | Holm p = 1 | 598.80 | 14.34 |
| ESM2-ridge | k-shot | 17 | 0.517 [0.236, 0.952] | Holm p = 1 | 505.91 | 17.05 |
| AE-Linear | k-shot | 18 | 0.525 [0.236, 1.001] | Holm p = 1 | 635.81 | 19.78 |
| scGPT-PCA-ridge | k-shot | 19 | 0.528 [0.250, 0.968] | Holm p = 1 | 491.12 | 18.83 |
| CellGemma-A-token (embedding baseline) | k-shot | 20 | 0.549 [0.252, 1.040] | Holm p = 1 | 652.75 | 13.98 |
| GenePT-ridge | k-shot | 21 | 0.587 [0.241, 1.134] | Holm p = 1 | 518.05 | 16.77 |
| DeKegel-RF | k-shot | 22 | 0.739 [0.324, 1.343] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 23 | 0.833 [0.347, 1.572] | Holm p = 1 | 887.64 | 249.22 |
| NetProp | k-shot | 24 | 0.997 [0.996, 0.999] | Holm p = 1 | 364.56 | 104.00 |
| Opal-v1-API-K562 | k-shot | 25 | 1.175 [0.361, 4.817] | Holm p = 1 | 836.21 | 28.92 |
| GEARS-fitness | k-shot | 26 | 1.199 [0.511, 1.941] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 50, mid

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.410 [0.241, 0.696] |  | 350.35 | 8.28 |
| Singles-ridge | k-shot | 2 | 0.411 [0.242, 0.697] | Holm p = 1 | 387.49 | 8.94 |
| MID | k-shot | 2 | 0.411 [0.242, 0.697] | Holm p = 1 | 350.75 | 8.98 |
| MIN | k-shot | 4 | 0.415 [0.246, 0.698] | Holm p = 1 | 351.06 | 8.22 |
| UCE-33L-ridge | k-shot | 5 | 0.417 [0.245, 0.708] | Holm p = 1 | 509.94 | 17.98 |
| FS_LIN5_lam | k-shot | 5 | 0.417 [0.249, 0.701] | Holm p = 1 | 350.47 | 8.17 |
| scFoundation-ridge | k-shot | 7 | 0.418 [0.247, 0.706] | Holm p = 1 | 510.18 | 17.17 |
| Geneformer-v2-ridge | k-shot | 8 | 0.438 [0.257, 0.744] | Holm p = 1 | 510.18 | 18.09 |
| scGPT-pancancer-ridge | k-shot | 9 | 0.449 [0.263, 0.772] | Holm p = 1 | 508.79 | 17.48 |
| GeneCompass-ridge | k-shot | 10 | 0.452 [0.267, 0.770] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-human-ridge | k-shot | 11 | 0.467 [0.262, 0.802] | Holm p = 1 | 510.16 | 17.02 |
| NG-MC | k-shot | 12 | 0.477 [0.260, 0.819] | Holm p = 1 | 487.06 | 22.77 |
| scPRINT-ridge | k-shot | 13 | 0.491 [0.274, 0.830] | Holm p = 1 | 510.15 | 17.31 |
| AE-Linear | k-shot | 14 | 0.509 [0.277, 0.885] | Holm p = 1 | 635.81 | 19.78 |
| Geneformer-104M-ridge | k-shot | 15 | 0.511 [0.279, 0.847] | Holm p = 1 | 528.39 | 18.08 |
| ESM2-ridge | k-shot | 16 | 0.513 [0.280, 0.859] | Holm p = 1 | 505.91 | 17.05 |
| CellGemma-A-token (embedding baseline) | k-shot | 17 | 0.517 [0.280, 0.890] | Holm p = 1 | 652.75 | 13.98 |
| SCimilarity-ridge | k-shot | 18 | 0.526 [0.275, 0.899] | Holm p = 1 | 598.80 | 14.34 |
| scBIG-module-ridge | k-shot | 19 | 0.530 [0.285, 0.944] | Holm p = 1 | 461.85 | 13.89 |
| scGPT-PCA-ridge | k-shot | 20 | 0.546 [0.291, 0.947] | Holm p = 1 | 491.12 | 18.83 |
| GenePT-ridge | k-shot | 21 | 0.563 [0.282, 0.977] | Holm p = 1 | 518.05 | 16.77 |
| DeKegel-RF | k-shot | 22 | 0.772 [0.331, 1.281] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 23 | 0.809 [0.350, 1.450] | Holm p = 1 | 887.64 | 249.22 |
| Opal-v1-API-K562 | k-shot | 24 | 0.891 [0.328, 2.959] | Holm p = 1 | 836.21 | 28.92 |
| NetProp | k-shot | 25 | 0.997 [0.994, 1.000] | Holm p = 1 | 364.56 | 104.00 |
| GEARS-fitness | k-shot | 26 | 1.276 [0.619, 2.112] | Holm p = 1 | 925.56 | 42.97 |

#### Locked test, k = 50, unknown

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader | Peak RAM MiB | CPU s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| ADD | k-shot | 1 | 0.441 [0.213, 0.770] |  | 350.35 | 8.28 |
| Singles-ridge | k-shot | 2 | 0.442 [0.213, 0.770] | Holm p = 1 | 387.49 | 8.94 |
| MID | k-shot | 3 | 0.443 [0.213, 0.771] | Holm p = 1 | 350.75 | 8.98 |
| MIN | k-shot | 4 | 0.446 [0.214, 0.773] | Holm p = 1 | 351.06 | 8.22 |
| Opal-v1-API-K562 | k-shot | 5 | 0.447 [0.217, 0.773] | Holm p = 1 | 836.21 | 28.92 |
| FS_LIN5_lam | k-shot | 5 | 0.447 [0.213, 0.773] | Holm p = 1 | 350.47 | 8.17 |
| UCE-33L-ridge | k-shot | 7 | 0.455 [0.214, 0.784] | Holm p = 1 | 509.94 | 17.98 |
| NG-MC | k-shot | 8 | 0.456 [0.217, 0.800] | Holm p = 1 | 487.06 | 22.77 |
| scFoundation-ridge | k-shot | 9 | 0.464 [0.215, 0.785] | Holm p = 1 | 510.18 | 17.17 |
| Geneformer-v2-ridge | k-shot | 10 | 0.483 [0.217, 0.808] | Holm p = 1 | 510.18 | 18.09 |
| GeneCompass-ridge | k-shot | 11 | 0.500 [0.218, 0.837] | Holm p = 1 | 509.44 | 18.20 |
| scGPT-human-ridge | k-shot | 12 | 0.505 [0.216, 0.849] | Holm p = 1 | 510.16 | 17.02 |
| scGPT-pancancer-ridge | k-shot | 13 | 0.511 [0.219, 0.864] | Holm p = 1 | 508.79 | 17.48 |
| scPRINT-ridge | k-shot | 14 | 0.555 [0.227, 0.923] | Holm p = 1 | 510.15 | 17.31 |
| ESM2-ridge | k-shot | 15 | 0.564 [0.227, 0.937] | Holm p = 1 | 505.91 | 17.05 |
| AE-Linear | k-shot | 16 | 0.571 [0.232, 0.970] | Holm p = 1 | 635.81 | 19.78 |
| scBIG-module-ridge | k-shot | 17 | 0.588 [0.241, 1.013] | Holm p = 1 | 461.85 | 13.89 |
| scGPT-PCA-ridge | k-shot | 18 | 0.590 [0.243, 0.992] | Holm p = 1 | 491.12 | 18.83 |
| SCimilarity-ridge | k-shot | 19 | 0.596 [0.238, 1.046] | Holm p = 1 | 598.80 | 14.34 |
| Geneformer-104M-ridge | k-shot | 20 | 0.601 [0.241, 1.019] | Holm p = 1 | 528.39 | 18.08 |
| GenePT-ridge | k-shot | 21 | 0.622 [0.242, 1.079] | Holm p = 1 | 518.05 | 16.77 |
| CellGemma-A-token (embedding baseline) | k-shot | 22 | 0.632 [0.259, 1.118] | Holm p = 1 | 652.75 | 13.98 |
| DeKegel-RF | k-shot | 23 | 0.838 [0.286, 1.548] | Holm p = 1 | 495.46 | 114.06 |
| GenePert | k-shot | 24 | 0.863 [0.304, 1.830] | Holm p = 1 | 887.64 | 249.22 |
| NetProp | k-shot | 25 | 0.998 [0.997, 0.999] | Holm p = 1 | 364.56 | 104.00 |
| GEARS-fitness | k-shot | 26 | 1.278 [0.466, 2.926] | Holm p = 1 | 925.56 | 42.97 |

</details>

<details>
<summary>Peak RAM and CPU by method and track</summary>

| Track | Method | Peak RAM MiB | Process CPU s |
| --- | --- | ---: | ---: |
| Development | ADD | 557.59 | 26.77 |
| Development | AE-Linear | 791.33 | 67.88 |
| Development | CellGemma-A-token (embedding baseline) | 803.91 | 37.48 |
| Development | DeKegel-RF | 705.08 | 236.80 |
| Development | ESM2-ridge | 690.54 | 39.58 |
| Development | FS_LIN5_lam | 558.29 | 26.88 |
| Development | GEARS-fitness | 1211.15 | 255.48 |
| Development | GeneCompass-ridge | 692.88 | 40.02 |
| Development | GenePT-ridge | 714.34 | 39.86 |
| Development | GenePert | 2334.18 | 165.45 |
| Development | Geneformer-104M-ridge | 686.70 | 44.47 |
| Development | Geneformer-v2-ridge | 693.59 | 40.23 |
| Development | MID | 558.13 | 27.03 |
| Development | MIN | 558.55 | 26.67 |
| Development | NG-MC | 641.63 | 169.44 |
| Development | NetProp | 567.59 | 73.19 |
| Development | Opal-v1-API-K562 | 1071.80 | 33.64 |
| Development | SCimilarity-ridge | 750.58 | 34.58 |
| Development | Singles-ridge | 559.36 | 25.59 |
| Development | UCE-33L-ridge | 690.81 | 41.06 |
| Development | scBIG-module-ridge | 632.45 | 25.75 |
| Development | scFoundation-ridge | 692.50 | 34.69 |
| Development | scGPT-PCA-ridge | 666.01 | 42.83 |
| Development | scGPT-human-ridge | 691.59 | 42.08 |
| Development | scGPT-pancancer-ridge | 691.89 | 42.50 |
| Development | scPRINT-ridge | 691.91 | 33.52 |
| Retrospective SHEN26 | ADD | 258.21 | 1.38 |
| Retrospective SHEN26 | AE-Linear | 542.74 | 3.41 |
| Retrospective SHEN26 | CellGemma-A-token (embedding baseline) | 560.18 | 3.34 |
| Retrospective SHEN26 | DeKegel-RF | 402.19 | 8.39 |
| Retrospective SHEN26 | ESM2-ridge | 410.77 | 1.91 |
| Retrospective SHEN26 | FS_LIN5_lam | 258.07 | 1.31 |
| Retrospective SHEN26 | GEARS-fitness | 835.38 | 18.81 |
| Retrospective SHEN26 | GeneCompass-ridge | 413.49 | 2.48 |
| Retrospective SHEN26 | GenePT-ridge | 425.59 | 1.92 |
| Retrospective SHEN26 | GenePert | 795.48 | 233.98 |
| Retrospective SHEN26 | Geneformer-104M-ridge | 436.43 | 2.72 |
| Retrospective SHEN26 | Geneformer-v2-ridge | 415.00 | 2.58 |
| Retrospective SHEN26 | MID | 260.62 | 1.33 |
| Retrospective SHEN26 | MIN | 258.65 | 1.39 |
| Retrospective SHEN26 | NG-MC | 412.61 | 6.92 |
| Retrospective SHEN26 | NetProp | 271.36 | 10.72 |
| Retrospective SHEN26 | Opal-v1-API-K562 | 719.59 | 2.55 |
| Retrospective SHEN26 | SCimilarity-ridge | 505.31 | 2.41 |
| Retrospective SHEN26 | Singles-ridge | 295.15 | 1.42 |
| Retrospective SHEN26 | UCE-33L-ridge | 415.40 | 2.58 |
| Retrospective SHEN26 | scBIG-module-ridge | 369.09 | 2.70 |
| Retrospective SHEN26 | scFoundation-ridge | 415.68 | 2.34 |
| Retrospective SHEN26 | scGPT-PCA-ridge | 398.89 | 2.55 |
| Retrospective SHEN26 | scGPT-human-ridge | 414.30 | 2.41 |
| Retrospective SHEN26 | scGPT-pancancer-ridge | 413.54 | 2.47 |
| Retrospective SHEN26 | scPRINT-ridge | 414.61 | 2.23 |
| Locked test | ADD | 350.35 | 8.28 |
| Locked test | AE-Linear | 635.81 | 19.78 |
| Locked test | CellGemma-A-token (embedding baseline) | 652.75 | 13.98 |
| Locked test | DeKegel-RF | 495.46 | 114.06 |
| Locked test | ESM2-ridge | 505.91 | 17.05 |
| Locked test | FS_LIN5_lam | 350.47 | 8.17 |
| Locked test | GEARS-fitness | 925.56 | 42.97 |
| Locked test | GeneCompass-ridge | 509.44 | 18.20 |
| Locked test | GenePT-ridge | 518.05 | 16.77 |
| Locked test | GenePert | 887.64 | 249.22 |
| Locked test | Geneformer-104M-ridge | 528.39 | 18.08 |
| Locked test | Geneformer-v2-ridge | 510.18 | 18.09 |
| Locked test | MID | 350.75 | 8.98 |
| Locked test | MIN | 351.06 | 8.22 |
| Locked test | NG-MC | 487.06 | 22.77 |
| Locked test | NetProp | 364.56 | 104.00 |
| Locked test | Opal-v1-API-K562 | 836.21 | 28.92 |
| Locked test | SCimilarity-ridge | 598.80 | 14.34 |
| Locked test | Singles-ridge | 387.49 | 8.94 |
| Locked test | UCE-33L-ridge | 509.94 | 17.98 |
| Locked test | scBIG-module-ridge | 461.85 | 13.89 |
| Locked test | scFoundation-ridge | 510.18 | 17.17 |
| Locked test | scGPT-PCA-ridge | 491.12 | 18.83 |
| Locked test | scGPT-human-ridge | 510.16 | 17.02 |
| Locked test | scGPT-pancancer-ridge | 508.79 | 17.48 |
| Locked test | scPRINT-ridge | 510.15 | 17.31 |

</details>

### CellGemma evaluation

CellGemma was built to predict gene expression and was adapted here to predict growth.
CellGemma-A-token (embedding baseline) is the registered row because it had the lowest development selection error.

Route B. Withdrawn before holdout scoring because full generation was impractical on the RTX 4060.

| Route | Track | k | MSE / MID | Point rank |
| --- | --- | ---: | ---: | ---: |
| CellGemma-A-token (embedding baseline) | Development | 0 | 1.577 | 10 |
| CellGemma-A-token (embedding baseline) | Development | 5 | 1.145 | 22 |
| CellGemma-A-token (embedding baseline) | Development | 10 | 0.958 | 21 |
| CellGemma-A-token (embedding baseline) | Development | 20 | 0.771 | 21 |
| CellGemma-A-token (embedding baseline) | Development | 50 | 0.664 | 21 |
| CellGemma-A-token (embedding baseline) | Retrospective SHEN26 | 0 | 1.040 | 8 |
| CellGemma-A-token (embedding baseline) | Retrospective SHEN26 | 5 | 1.296 | 16 |
| CellGemma-A-token (embedding baseline) | Retrospective SHEN26 | 10 | 1.205 | 11 |
| CellGemma-A-token (embedding baseline) | Retrospective SHEN26 | 20 | 1.131 | 13 |
| CellGemma-A-token (embedding baseline) | Retrospective SHEN26 | 50 | 1.006 | 17 |
| CellGemma-A-token (embedding baseline) | Locked test | 0 | 1.639 | 12 |
| CellGemma-A-token (embedding baseline) | Locked test | 5 | 1.013 | 22 |
| CellGemma-A-token (embedding baseline) | Locked test | 10 | 0.887 | 21 |
| CellGemma-A-token (embedding baseline) | Locked test | 20 | 0.729 | 22 |
| CellGemma-A-token (embedding baseline) | Locked test | 50 | 0.615 | 22 |

GPU precompute recorded 1.39 hours on the NVIDIA GeForce RTX 4060. Peak reserved VRAM was 4186.00 MiB and peak host RAM was 11444.95 MiB. The process used 16835.20 CPU seconds. The BF16 checkpoint was 15,461,140,028 bytes. These measurements cover the recorded sessions. One interrupted session lacks resource accounting.

### Pending or incomplete entries

- **PARPI25**. Source and licence unverified.

## Restricted-licence labs

These tables report per-lab scores for the registered methods. Each cell shows MSE / MID and its within-lab rank. Raw inputs and rebuilt labels stay outside the checkout. The public checkout reproduces these scores from aggregate error summaries and checksummed receipts.

DU17 is part of registered development. HAN17, KLINGBEIL24 and SCHEMATIC25 are part of the registered locked test. ABBVIE25 was excluded from the 17-lab round because its original integer construct counts could not be verified. The supplemental ABBVIE25 evaluation uses the published-abundance candidate as an exploratory holdout. PARPI25 is pending a verified source and licence. [Supplemental registration](supplemental-registration.json)

### DU17 (restricted licence)

Noise ceiling (replicate MSE / MID, k = 0). 2.236 over 1 of 1 units.

| Method | Variant | k = 0 | k = 5 | k = 10 | k = 20 | k = 50 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| ADD | frozen | 2.441 (#18) | 2.441 (#44) | 2.441 (#44) | 2.441 (#44) | 2.441 (#44) |
| ADD | k-shot | — | 0.770 (#11) | 0.577 (#7) | 0.546 (#7) | 0.483 (#2) |
| AE-Linear | frozen | 2.906 (#25) | 2.907 (#51) | 2.906 (#51) | 2.907 (#51) | 2.907 (#51) |
| AE-Linear | k-shot | — | 0.818 (#19) | 0.624 (#21) | 0.567 (#19) | 0.502 (#19) |
| CellGemma-A-token (embedding baseline) | frozen | 2.085 (#8) | 2.085 (#34) | 2.085 (#34) | 2.085 (#34) | 2.085 (#34) |
| CellGemma-A-token (embedding baseline) | k-shot | — | 0.825 (#21) | 0.638 (#23) | 0.588 (#22) | 0.521 (#22) |
| DeKegel-RF | frozen | 2.706 (#23) | 2.706 (#49) | 2.705 (#49) | 2.706 (#49) | 2.706 (#49) |
| DeKegel-RF | k-shot | — | 1.249 (#31) | 0.983 (#26) | 0.932 (#25) | 0.792 (#25) |
| ESM2-ridge | frozen | 2.179 (#15) | 2.179 (#41) | 2.179 (#41) | 2.179 (#41) | 2.179 (#41) |
| ESM2-ridge | k-shot | — | 0.790 (#15) | 0.600 (#18) | 0.566 (#18) | 0.506 (#21) |
| FS_LIN5_lam | k-shot | — | 0.743 (#6) | 0.575 (#5) | 0.540 (#2) | 0.482 (#1) |
| GEARS-fitness | frozen | 1.197 (#5) | 1.197 (#30) | 1.197 (#31) | 1.197 (#31) | 1.197 (#31) |
| GEARS-fitness | k-shot | — | 1.125 (#29) | 0.941 (#25) | 0.932 (#25) | 0.799 (#26) |
| GeneCompass-ridge | frozen | 2.111 (#11) | 2.111 (#37) | 2.111 (#37) | 2.111 (#37) | 2.111 (#37) |
| GeneCompass-ridge | k-shot | — | 0.725 (#2) | 0.578 (#9) | 0.546 (#7) | 0.486 (#7) |
| GenePT-ridge | frozen | 2.253 (#17) | 2.253 (#43) | 2.253 (#43) | 2.252 (#43) | 2.253 (#43) |
| GenePT-ridge | k-shot | — | 0.783 (#13) | 0.586 (#15) | 0.556 (#16) | 0.501 (#18) |
| GenePert | frozen | 2.521 (#21) | 2.521 (#47) | 2.521 (#47) | 2.521 (#47) | 2.521 (#47) |
| GenePert | k-shot | — | 0.868 (#23) | 0.658 (#24) | 0.594 (#23) | 0.530 (#23) |
| Geneformer-104M-ridge | frozen | 2.637 (#22) | 2.637 (#48) | 2.636 (#48) | 2.637 (#48) | 2.637 (#48) |
| Geneformer-104M-ridge | k-shot | — | 0.810 (#17) | 0.600 (#18) | 0.555 (#14) | 0.497 (#17) |
| Geneformer-v2-ridge | frozen | 2.142 (#14) | 2.142 (#40) | 2.142 (#40) | 2.142 (#40) | 2.142 (#40) |
| Geneformer-v2-ridge | k-shot | — | 0.748 (#10) | 0.582 (#12) | 0.547 (#12) | 0.488 (#11) |
| MID | frozen | 1.000 (#2) | 1.000 (#26) | 1.000 (#28) | 1.000 (#28) | 1.000 (#28) |
| MID | k-shot | — | 0.786 (#14) | 0.575 (#5) | 0.546 (#7) | 0.483 (#2) |
| MIN | frozen | 0.485 (#1) | 0.485 (#1) | 0.485 (#1) | 0.485 (#1) | 0.485 (#6) |
| MIN | k-shot | — | 0.820 (#20) | 0.579 (#11) | 0.546 (#7) | 0.484 (#5) |
| NG-MC | frozen | 2.462 (#19) | 2.462 (#45) | 2.462 (#45) | 2.462 (#45) | 2.462 (#45) |
| NG-MC | k-shot | — | 0.816 (#18) | 0.585 (#13) | 0.546 (#7) | 0.486 (#7) |
| NetProp | frozen | 1.000 (#2) | 1.000 (#26) | 1.000 (#28) | 1.000 (#28) | 1.000 (#28) |
| NetProp | k-shot | — | 0.999 (#25) | 0.998 (#27) | 0.996 (#27) | 0.990 (#27) |
| Opal-v1-API-K562 | frozen | 1.027 (#4) | 1.027 (#28) | 1.027 (#30) | 1.027 (#30) | 1.027 (#30) |
| Opal-v1-API-K562 | k-shot | — | 0.949 (#24) | 0.623 (#20) | 0.628 (#24) | 0.532 (#24) |
| SCimilarity-ridge | frozen | 2.509 (#20) | 2.509 (#46) | 2.509 (#46) | 2.509 (#46) | 2.509 (#46) |
| SCimilarity-ridge | k-shot | — | 0.781 (#12) | 0.593 (#17) | 0.560 (#17) | 0.491 (#14) |
| Singles-ridge | frozen | 1.448 (#6) | 1.448 (#32) | 1.448 (#32) | 1.447 (#32) | 1.448 (#32) |
| Singles-ridge | k-shot | — | 0.745 (#9) | 0.570 (#2) | 0.543 (#4) | 0.483 (#2) |
| UCE-33L-ridge | frozen | 2.117 (#13) | 2.117 (#39) | 2.117 (#39) | 2.117 (#39) | 2.117 (#39) |
| UCE-33L-ridge | k-shot | — | 0.729 (#3) | 0.574 (#4) | 0.543 (#4) | 0.487 (#9) |
| scBIG-module-ridge | frozen | 1.529 (#7) | 1.529 (#33) | 1.529 (#33) | 1.529 (#33) | 1.529 (#33) |
| scBIG-module-ridge | k-shot | — | 0.809 (#16) | 0.585 (#13) | 0.573 (#21) | 0.496 (#16) |
| scFoundation-ridge | frozen | 2.102 (#10) | 2.102 (#36) | 2.102 (#36) | 2.102 (#36) | 2.102 (#36) |
| scFoundation-ridge | k-shot | — | 0.733 (#5) | 0.571 (#3) | 0.542 (#3) | 0.487 (#9) |
| scGPT-PCA-ridge | frozen | 2.869 (#24) | 2.869 (#50) | 2.869 (#50) | 2.869 (#50) | 2.869 (#50) |
| scGPT-PCA-ridge | k-shot | — | 0.828 (#22) | 0.630 (#22) | 0.572 (#20) | 0.504 (#20) |
| scGPT-human-ridge | frozen | 2.111 (#11) | 2.111 (#37) | 2.111 (#37) | 2.111 (#37) | 2.111 (#37) |
| scGPT-human-ridge | k-shot | — | 0.743 (#6) | 0.578 (#9) | 0.553 (#13) | 0.488 (#11) |
| scGPT-pancancer-ridge | frozen | 2.099 (#9) | 2.099 (#35) | 2.099 (#35) | 2.099 (#35) | 2.099 (#35) |
| scGPT-pancancer-ridge | k-shot | — | 0.732 (#4) | 0.577 (#7) | 0.545 (#6) | 0.488 (#11) |
| scPRINT-ridge | frozen | 2.195 (#16) | 2.195 (#42) | 2.195 (#42) | 2.195 (#42) | 2.195 (#42) |
| scPRINT-ridge | k-shot | — | 0.744 (#8) | 0.586 (#15) | 0.555 (#14) | 0.491 (#14) |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

### HAN17 (restricted licence)

Noise ceiling (replicate MSE / MID). No matched replicate units.

| Method | Variant | k = 0 | k = 5 | k = 10 | k = 20 | k = 50 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| ADD | frozen | 0.424 (#1) | 0.424 (#1) | 0.424 (#1) | 0.424 (#1) | 0.424 (#1) |
| ADD | k-shot | — | 0.635 (#3) | 0.543 (#3) | 0.532 (#4) | 0.450 (#3) |
| AE-Linear | frozen | 0.843 (#3) | 0.843 (#6) | 0.843 (#13) | 0.843 (#16) | 0.843 (#17) |
| AE-Linear | k-shot | — | 1.283 (#21) | 1.069 (#25) | 1.039 (#25) | 0.881 (#20) |
| CellGemma-A-token (embedding baseline) | frozen | 2.163 (#10) | 2.163 (#34) | 2.163 (#34) | 2.163 (#34) | 2.162 (#35) |
| CellGemma-A-token (embedding baseline) | k-shot | — | 1.766 (#32) | 1.431 (#31) | 1.343 (#32) | 1.103 (#31) |
| DeKegel-RF | frozen | 2.383 (#11) | 2.383 (#35) | 2.383 (#35) | 2.383 (#35) | 2.382 (#36) |
| DeKegel-RF | k-shot | — | 1.942 (#33) | 1.993 (#33) | 1.647 (#33) | 1.506 (#33) |
| ESM2-ridge | frozen | 4.314 (#17) | 4.314 (#42) | 4.314 (#42) | 4.314 (#43) | 4.313 (#43) |
| ESM2-ridge | k-shot | — | 1.479 (#25) | 1.055 (#23) | 0.995 (#20) | 0.880 (#19) |
| FS_LIN5_lam | k-shot | — | 1.667 (#30) | 0.915 (#17) | 0.550 (#7) | 0.468 (#8) |
| GEARS-fitness | frozen | 6.000 (#25) | 6.000 (#51) | 6.000 (#51) | 6.000 (#51) | 5.997 (#51) |
| GEARS-fitness | k-shot | — | 5.534 (#50) | 5.192 (#50) | 4.309 (#42) | 3.598 (#40) |
| GeneCompass-ridge | frozen | 4.715 (#23) | 4.715 (#48) | 4.715 (#48) | 4.715 (#49) | 4.713 (#49) |
| GeneCompass-ridge | k-shot | — | 1.388 (#23) | 0.857 (#15) | 0.727 (#14) | 0.640 (#13) |
| GenePT-ridge | frozen | 4.325 (#19) | 4.325 (#44) | 4.325 (#44) | 4.325 (#45) | 4.324 (#45) |
| GenePT-ridge | k-shot | — | 1.744 (#31) | 1.374 (#30) | 1.256 (#29) | 1.054 (#29) |
| GenePert | frozen | 3.662 (#15) | 3.662 (#40) | 3.662 (#40) | 3.662 (#40) | 3.661 (#41) |
| GenePert | k-shot | — | 2.950 (#38) | 2.623 (#36) | 2.602 (#36) | 2.009 (#34) |
| Geneformer-104M-ridge | frozen | 0.983 (#5) | 0.983 (#10) | 0.983 (#18) | 0.983 (#19) | 0.982 (#23) |
| Geneformer-104M-ridge | k-shot | — | 1.504 (#26) | 1.222 (#27) | 1.219 (#28) | 1.033 (#27) |
| Geneformer-v2-ridge | frozen | 4.514 (#21) | 4.514 (#46) | 4.514 (#46) | 4.514 (#47) | 4.512 (#47) |
| Geneformer-v2-ridge | k-shot | — | 1.086 (#17) | 0.723 (#9) | 0.641 (#11) | 0.585 (#11) |
| MID | frozen | 1.000 (#6) | 1.000 (#12) | 1.000 (#19) | 1.000 (#21) | 1.000 (#25) |
| MID | k-shot | — | 0.787 (#5) | 0.569 (#5) | 0.537 (#6) | 0.454 (#5) |
| MIN | frozen | 2.830 (#13) | 2.830 (#37) | 2.830 (#38) | 2.830 (#38) | 2.829 (#38) |
| MIN | k-shot | — | 1.326 (#22) | 0.755 (#11) | 0.598 (#9) | 0.465 (#6) |
| NG-MC | frozen | 0.430 (#2) | 0.430 (#2) | 0.430 (#2) | 0.430 (#2) | 0.430 (#2) |
| NG-MC | k-shot | — | 0.646 (#4) | 0.554 (#4) | 0.536 (#5) | 0.465 (#6) |
| NetProp | frozen | 1.000 (#6) | 1.000 (#12) | 1.000 (#19) | 1.000 (#21) | 1.000 (#25) |
| NetProp | k-shot | — | 1.000 (#12) | 1.000 (#19) | 1.000 (#21) | 0.999 (#24) |
| Opal-v1-API-K562 | frozen | 1.261 (#9) | 1.261 (#20) | 1.261 (#28) | 1.261 (#31) | 1.262 (#32) |
| Opal-v1-API-K562 | k-shot | — | 1.008 (#15) | 0.748 (#10) | 0.690 (#12) | 0.619 (#12) |
| SCimilarity-ridge | frozen | 1.033 (#8) | 1.033 (#16) | 1.034 (#22) | 1.034 (#24) | 1.033 (#27) |
| SCimilarity-ridge | k-shot | — | 1.648 (#29) | 1.462 (#32) | 1.258 (#30) | 1.101 (#30) |
| Singles-ridge | frozen | 2.725 (#12) | 2.725 (#36) | 2.726 (#37) | 2.725 (#37) | 2.725 (#37) |
| Singles-ridge | k-shot | — | 0.898 (#8) | 0.577 (#6) | 0.518 (#3) | 0.452 (#4) |
| UCE-33L-ridge | frozen | 4.651 (#22) | 4.651 (#47) | 4.651 (#47) | 4.651 (#48) | 4.650 (#48) |
| UCE-33L-ridge | k-shot | — | 0.981 (#9) | 0.629 (#7) | 0.562 (#8) | 0.486 (#9) |
| scBIG-module-ridge | frozen | 3.168 (#14) | 3.168 (#39) | 3.169 (#39) | 3.168 (#39) | 3.167 (#39) |
| scBIG-module-ridge | k-shot | — | 1.588 (#28) | 1.281 (#29) | 1.136 (#27) | 0.975 (#22) |
| scFoundation-ridge | frozen | 4.736 (#24) | 4.737 (#49) | 4.737 (#49) | 4.736 (#50) | 4.735 (#50) |
| scFoundation-ridge | k-shot | — | 0.992 (#11) | 0.663 (#8) | 0.598 (#9) | 0.527 (#10) |
| scGPT-PCA-ridge | frozen | 0.845 (#4) | 0.845 (#7) | 0.845 (#14) | 0.845 (#17) | 0.845 (#18) |
| scGPT-PCA-ridge | k-shot | — | 1.476 (#24) | 1.132 (#26) | 1.083 (#26) | 0.927 (#21) |
| scGPT-human-ridge | frozen | 4.386 (#20) | 4.386 (#45) | 4.386 (#45) | 4.386 (#46) | 4.384 (#46) |
| scGPT-human-ridge | k-shot | — | 1.177 (#19) | 0.872 (#16) | 0.724 (#13) | 0.671 (#15) |
| scGPT-pancancer-ridge | frozen | 4.213 (#16) | 4.213 (#41) | 4.214 (#41) | 4.213 (#41) | 4.212 (#42) |
| scGPT-pancancer-ridge | k-shot | — | 1.165 (#18) | 0.788 (#12) | 0.800 (#15) | 0.669 (#14) |
| scPRINT-ridge | frozen | 4.319 (#18) | 4.319 (#43) | 4.319 (#43) | 4.319 (#44) | 4.318 (#44) |
| scPRINT-ridge | k-shot | — | 1.542 (#27) | 1.061 (#24) | 0.871 (#18) | 0.813 (#16) |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

### KLINGBEIL24 (restricted licence)

Noise ceiling (replicate MSE / MID, k = 0). 0.136 over 1 of 22 units.

| Method | Variant | k = 0 | k = 5 | k = 10 | k = 20 | k = 50 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| ADD | frozen | 1.450 (#17) | 1.450 (#40) | 1.450 (#41) | 1.450 (#42) | 1.450 (#42) |
| ADD | k-shot | — | 0.966 (#6) | 0.849 (#4) | 0.739 (#4) | 0.647 (#2) |
| AE-Linear | frozen | 1.375 (#13) | 1.375 (#36) | 1.375 (#37) | 1.375 (#38) | 1.376 (#38) |
| AE-Linear | k-shot | — | 1.085 (#17) | 0.945 (#16) | 0.815 (#14) | 0.712 (#14) |
| CellGemma-A-token (embedding baseline) | frozen | 1.525 (#20) | 1.525 (#44) | 1.525 (#45) | 1.525 (#45) | 1.525 (#45) |
| CellGemma-A-token (embedding baseline) | k-shot | — | 1.133 (#24) | 0.964 (#18) | 0.836 (#17) | 0.733 (#17) |
| DeKegel-RF | frozen | 1.228 (#8) | 1.228 (#30) | 1.228 (#31) | 1.229 (#32) | 1.229 (#33) |
| DeKegel-RF | k-shot | — | 1.665 (#50) | 1.471 (#42) | 1.244 (#33) | 1.095 (#31) |
| ESM2-ridge | frozen | 1.343 (#12) | 1.343 (#35) | 1.343 (#36) | 1.343 (#37) | 1.343 (#37) |
| ESM2-ridge | k-shot | — | 1.197 (#29) | 1.025 (#28) | 0.853 (#21) | 0.753 (#21) |
| FS_LIN5_lam | k-shot | — | 1.191 (#28) | 0.897 (#8) | 0.741 (#5) | 0.648 (#3) |
| GEARS-fitness | frozen | 1.599 (#23) | 1.599 (#47) | 1.599 (#48) | 1.599 (#48) | 1.600 (#49) |
| GEARS-fitness | k-shot | — | 2.380 (#51) | 2.099 (#51) | 1.765 (#51) | 1.589 (#48) |
| GeneCompass-ridge | frozen | 1.576 (#22) | 1.577 (#46) | 1.577 (#47) | 1.576 (#47) | 1.577 (#47) |
| GeneCompass-ridge | k-shot | — | 1.103 (#19) | 0.920 (#13) | 0.774 (#10) | 0.679 (#10) |
| GenePT-ridge | frozen | 1.302 (#9) | 1.302 (#31) | 1.302 (#33) | 1.301 (#34) | 1.302 (#34) |
| GenePT-ridge | k-shot | — | 1.311 (#33) | 1.092 (#29) | 0.914 (#23) | 0.799 (#22) |
| GenePert | frozen | 1.103 (#7) | 1.103 (#19) | 1.103 (#30) | 1.103 (#31) | 1.103 (#32) |
| GenePert | k-shot | — | 1.486 (#42) | 1.272 (#32) | 1.092 (#30) | 0.958 (#25) |
| Geneformer-104M-ridge | frozen | 1.312 (#11) | 1.312 (#34) | 1.312 (#35) | 1.312 (#36) | 1.312 (#36) |
| Geneformer-104M-ridge | k-shot | — | 1.141 (#25) | 0.986 (#22) | 0.847 (#20) | 0.746 (#20) |
| Geneformer-v2-ridge | frozen | 1.561 (#21) | 1.562 (#45) | 1.562 (#46) | 1.561 (#46) | 1.562 (#46) |
| Geneformer-v2-ridge | k-shot | — | 1.068 (#16) | 0.904 (#10) | 0.764 (#9) | 0.664 (#9) |
| MID | frozen | 1.000 (#4) | 1.000 (#8) | 1.000 (#25) | 1.000 (#27) | 1.000 (#28) |
| MID | k-shot | — | 0.931 (#3) | 0.834 (#1) | 0.735 (#1) | 0.648 (#3) |
| MIN | frozen | 0.899 (#1) | 0.899 (#1) | 0.899 (#9) | 0.899 (#22) | 0.899 (#23) |
| MIN | k-shot | — | 0.988 (#7) | 0.847 (#3) | 0.736 (#3) | 0.649 (#6) |
| NG-MC | frozen | 1.447 (#16) | 1.447 (#39) | 1.447 (#40) | 1.447 (#41) | 1.447 (#41) |
| NG-MC | k-shot | — | 1.001 (#12) | 0.915 (#12) | 0.795 (#13) | 0.695 (#13) |
| NetProp | frozen | 1.000 (#4) | 1.000 (#8) | 1.000 (#25) | 1.000 (#27) | 1.000 (#28) |
| NetProp | k-shot | — | 1.000 (#8) | 0.999 (#24) | 0.998 (#26) | 0.996 (#27) |
| Opal-v1-API-K562 | frozen | 1.000 (#4) | 1.000 (#8) | 1.000 (#25) | 1.000 (#27) | 1.000 (#28) |
| Opal-v1-API-K562 | k-shot | — | 0.931 (#3) | 0.834 (#1) | 0.735 (#1) | 0.648 (#3) |
| SCimilarity-ridge | frozen | 1.378 (#14) | 1.378 (#37) | 1.378 (#38) | 1.378 (#39) | 1.378 (#39) |
| SCimilarity-ridge | k-shot | — | 1.095 (#18) | 0.949 (#17) | 0.820 (#15) | 0.725 (#16) |
| Singles-ridge | frozen | 0.914 (#2) | 0.914 (#2) | 0.914 (#11) | 0.914 (#23) | 0.914 (#24) |
| Singles-ridge | k-shot | — | 1.026 (#13) | 0.871 (#5) | 0.742 (#6) | 0.646 (#1) |
| UCE-33L-ridge | frozen | 1.605 (#24) | 1.606 (#48) | 1.606 (#49) | 1.605 (#49) | 1.606 (#50) |
| UCE-33L-ridge | k-shot | — | 1.053 (#14) | 0.886 (#6) | 0.752 (#8) | 0.655 (#7) |
| scBIG-module-ridge | frozen | 0.964 (#3) | 0.964 (#5) | 0.964 (#18) | 0.964 (#25) | 0.964 (#26) |
| scBIG-module-ridge | k-shot | — | 1.142 (#26) | 0.970 (#20) | 0.820 (#15) | 0.713 (#15) |
| scFoundation-ridge | frozen | 1.606 (#25) | 1.607 (#49) | 1.607 (#50) | 1.606 (#50) | 1.607 (#51) |
| scFoundation-ridge | k-shot | — | 1.062 (#15) | 0.895 (#7) | 0.751 (#7) | 0.657 (#8) |
| scGPT-PCA-ridge | frozen | 1.302 (#9) | 1.302 (#31) | 1.302 (#33) | 1.302 (#35) | 1.302 (#34) |
| scGPT-PCA-ridge | k-shot | — | 1.107 (#23) | 0.977 (#21) | 0.838 (#18) | 0.735 (#18) |
| scGPT-human-ridge | frozen | 1.514 (#19) | 1.514 (#43) | 1.514 (#44) | 1.514 (#44) | 1.514 (#44) |
| scGPT-human-ridge | k-shot | — | 1.103 (#19) | 0.933 (#15) | 0.790 (#12) | 0.686 (#12) |
| scGPT-pancancer-ridge | frozen | 1.473 (#18) | 1.473 (#41) | 1.473 (#43) | 1.473 (#43) | 1.473 (#43) |
| scGPT-pancancer-ridge | k-shot | — | 1.106 (#22) | 0.930 (#14) | 0.781 (#11) | 0.683 (#11) |
| scPRINT-ridge | frozen | 1.417 (#15) | 1.417 (#38) | 1.417 (#39) | 1.417 (#40) | 1.417 (#40) |
| scPRINT-ridge | k-shot | — | 1.190 (#27) | 0.997 (#23) | 0.839 (#19) | 0.738 (#19) |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

### SCHEMATIC25 (restricted licence)

Noise ceiling (replicate MSE / MID, k = 0). 0.321 over 7 of 7 units.

| Method | Variant | k = 0 | k = 5 | k = 10 | k = 20 | k = 50 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| ADD | frozen | 1.635 (#15) | 1.635 (#36) | 1.635 (#38) | 1.635 (#38) | 1.635 (#41) |
| ADD | k-shot | — | 1.312 (#6) | 1.089 (#5) | 0.955 (#1) | 0.847 (#1) |
| AE-Linear | frozen | 1.787 (#19) | 1.787 (#42) | 1.787 (#42) | 1.787 (#45) | 1.787 (#45) |
| AE-Linear | k-shot | — | 1.605 (#33) | 1.317 (#23) | 1.142 (#23) | 1.017 (#22) |
| CellGemma-A-token (embedding baseline) | frozen | 1.359 (#4) | 1.359 (#10) | 1.359 (#25) | 1.359 (#27) | 1.359 (#27) |
| CellGemma-A-token (embedding baseline) | k-shot | — | 1.637 (#37) | 1.418 (#27) | 1.242 (#26) | 1.097 (#26) |
| DeKegel-RF | frozen | 3.252 (#25) | 3.252 (#51) | 3.252 (#51) | 3.252 (#51) | 3.252 (#51) |
| DeKegel-RF | k-shot | — | 2.257 (#47) | 1.932 (#45) | 1.670 (#40) | 1.504 (#36) |
| ESM2-ridge | frozen | 1.506 (#13) | 1.506 (#29) | 1.506 (#36) | 1.506 (#36) | 1.506 (#37) |
| ESM2-ridge | k-shot | — | 1.525 (#31) | 1.235 (#19) | 1.085 (#19) | 0.961 (#14) |
| FS_LIN5_lam | k-shot | — | 1.431 (#17) | 1.140 (#11) | 0.976 (#8) | 0.854 (#5) |
| GEARS-fitness | frozen | 1.871 (#21) | 1.871 (#44) | 1.871 (#44) | 1.871 (#47) | 1.871 (#47) |
| GEARS-fitness | k-shot | — | 2.283 (#48) | 2.067 (#49) | 1.735 (#41) | 1.572 (#38) |
| GeneCompass-ridge | frozen | 1.473 (#9) | 1.473 (#25) | 1.473 (#32) | 1.474 (#32) | 1.474 (#32) |
| GeneCompass-ridge | k-shot | — | 1.411 (#14) | 1.170 (#15) | 1.026 (#15) | 0.910 (#11) |
| GenePT-ridge | frozen | 1.607 (#14) | 1.607 (#35) | 1.607 (#37) | 1.607 (#37) | 1.607 (#40) |
| GenePT-ridge | k-shot | — | 1.709 (#39) | 1.375 (#26) | 1.202 (#25) | 1.079 (#25) |
| GenePert | frozen | 2.693 (#24) | 2.693 (#50) | 2.693 (#50) | 2.693 (#50) | 2.693 (#50) |
| GenePert | k-shot | — | 2.489 (#49) | 1.971 (#47) | 1.751 (#42) | 1.580 (#39) |
| Geneformer-104M-ridge | frozen | 1.954 (#22) | 1.954 (#45) | 1.954 (#46) | 1.954 (#48) | 1.954 (#48) |
| Geneformer-104M-ridge | k-shot | — | 1.466 (#21) | 1.246 (#21) | 1.095 (#21) | 0.974 (#17) |
| Geneformer-v2-ridge | frozen | 1.471 (#8) | 1.471 (#24) | 1.471 (#31) | 1.471 (#31) | 1.471 (#31) |
| Geneformer-v2-ridge | k-shot | — | 1.395 (#12) | 1.161 (#13) | 1.003 (#12) | 0.891 (#9) |
| MID | frozen | 1.000 (#1) | 1.000 (#1) | 1.000 (#1) | 1.000 (#9) | 1.000 (#19) |
| MID | k-shot | — | 1.306 (#5) | 1.105 (#7) | 0.962 (#3) | 0.849 (#3) |
| MIN | frozen | 1.445 (#5) | 1.445 (#18) | 1.445 (#28) | 1.445 (#28) | 1.445 (#28) |
| MIN | k-shot | — | 1.420 (#15) | 1.144 (#12) | 0.972 (#5) | 0.852 (#4) |
| NG-MC | frozen | 1.649 (#16) | 1.649 (#38) | 1.649 (#39) | 1.649 (#39) | 1.649 (#42) |
| NG-MC | k-shot | — | 1.404 (#13) | 1.162 (#14) | 1.019 (#14) | 0.906 (#10) |
| NetProp | frozen | 1.000 (#1) | 1.000 (#1) | 1.000 (#1) | 1.000 (#9) | 1.000 (#19) |
| NetProp | k-shot | — | 1.000 (#1) | 1.000 (#1) | 1.000 (#9) | 0.999 (#18) |
| Opal-v1-API-K562 | frozen | 1.014 (#3) | 1.014 (#4) | 1.014 (#4) | 1.014 (#13) | 1.014 (#21) |
| Opal-v1-API-K562 | k-shot | — | 1.318 (#7) | 1.121 (#10) | 0.974 (#6) | 0.866 (#7) |
| SCimilarity-ridge | frozen | 1.791 (#20) | 1.791 (#43) | 1.791 (#43) | 1.791 (#46) | 1.791 (#46) |
| SCimilarity-ridge | k-shot | — | 1.469 (#23) | 1.225 (#18) | 1.081 (#18) | 0.961 (#14) |
| Singles-ridge | frozen | 1.774 (#17) | 1.774 (#40) | 1.774 (#40) | 1.774 (#43) | 1.774 (#43) |
| Singles-ridge | k-shot | — | 1.331 (#8) | 1.095 (#6) | 0.958 (#2) | 0.848 (#2) |
| UCE-33L-ridge | frozen | 1.475 (#10) | 1.475 (#26) | 1.475 (#33) | 1.475 (#33) | 1.475 (#33) |
| UCE-33L-ridge | k-shot | — | 1.351 (#9) | 1.119 (#9) | 0.975 (#7) | 0.866 (#7) |
| scBIG-module-ridge | frozen | 1.995 (#23) | 1.995 (#46) | 1.995 (#48) | 1.995 (#49) | 1.995 (#49) |
| scBIG-module-ridge | k-shot | — | 1.606 (#34) | 1.325 (#24) | 1.134 (#22) | 1.028 (#23) |
| scFoundation-ridge | frozen | 1.463 (#6) | 1.463 (#19) | 1.463 (#29) | 1.463 (#29) | 1.463 (#29) |
| scFoundation-ridge | k-shot | — | 1.371 (#11) | 1.114 (#8) | 0.968 (#4) | 0.862 (#6) |
| scGPT-PCA-ridge | frozen | 1.780 (#18) | 1.780 (#41) | 1.780 (#41) | 1.780 (#44) | 1.780 (#44) |
| scGPT-PCA-ridge | k-shot | — | 1.530 (#32) | 1.306 (#22) | 1.161 (#24) | 1.030 (#24) |
| scGPT-human-ridge | frozen | 1.463 (#6) | 1.463 (#19) | 1.463 (#29) | 1.463 (#29) | 1.463 (#29) |
| scGPT-human-ridge | k-shot | — | 1.423 (#16) | 1.171 (#16) | 1.039 (#16) | 0.921 (#12) |
| scGPT-pancancer-ridge | frozen | 1.484 (#12) | 1.484 (#28) | 1.484 (#35) | 1.484 (#35) | 1.484 (#35) |
| scGPT-pancancer-ridge | k-shot | — | 1.466 (#21) | 1.206 (#17) | 1.058 (#17) | 0.939 (#13) |
| scPRINT-ridge | frozen | 1.481 (#11) | 1.481 (#27) | 1.481 (#34) | 1.481 (#34) | 1.481 (#34) |
| scPRINT-ridge | k-shot | — | 1.515 (#30) | 1.242 (#20) | 1.094 (#20) | 0.968 (#16) |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

### ABBVIE25 (restricted licence)

Noise ceiling (replicate MSE / MID, k = 0). 0.161 over 2 of 2 units.

| Method | Variant | k = 0 | k = 5 | k = 10 | k = 20 | k = 50 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| ADD | frozen | 1.107 (#16) | 1.107 (#35) | 1.107 (#40) | 1.107 (#40) | 1.107 (#40) |
| ADD | k-shot | — | 1.056 (#16) | 0.901 (#11) | 0.776 (#3) | 0.638 (#1) |
| AE-Linear | frozen | 1.105 (#15) | 1.105 (#34) | 1.105 (#39) | 1.105 (#39) | 1.105 (#39) |
| AE-Linear | k-shot | — | 1.077 (#29) | 0.907 (#14) | 0.784 (#14) | 0.651 (#16) |
| DeKegel-RF | frozen | 1.441 (#23) | 1.441 (#47) | 1.441 (#47) | 1.441 (#47) | 1.441 (#47) |
| DeKegel-RF | k-shot | — | 1.204 (#45) | 1.061 (#38) | 0.878 (#29) | 0.732 (#23) |
| ESM2-ridge | frozen | 0.921 (#8) | 0.921 (#8) | 0.921 (#22) | 0.921 (#31) | 0.921 (#31) |
| ESM2-ridge | k-shot | — | 1.086 (#31) | 0.937 (#26) | 0.825 (#24) | 0.668 (#18) |
| FS_LIN5_lam | k-shot | — | 1.071 (#24) | 0.905 (#13) | 0.781 (#9) | 0.638 (#1) |
| GEARS-fitness | frozen | 1.171 (#20) | 1.171 (#42) | 1.171 (#44) | 1.171 (#44) | 1.171 (#44) |
| GEARS-fitness | k-shot | — | 1.168 (#41) | 1.029 (#37) | 0.849 (#28) | 0.699 (#22) |
| GeneCompass-ridge | frozen | 0.814 (#4) | 0.814 (#4) | 0.814 (#4) | 0.813 (#21) | 0.814 (#27) |
| GeneCompass-ridge | k-shot | — | 1.063 (#20) | 0.921 (#22) | 0.786 (#15) | 0.644 (#11) |
| GenePT-ridge | frozen | 0.958 (#9) | 0.958 (#9) | 0.958 (#27) | 0.958 (#32) | 0.958 (#32) |
| GenePT-ridge | k-shot | — | 1.129 (#39) | 1.002 (#35) | 0.832 (#27) | 0.682 (#20) |
| GenePert | frozen | 1.297 (#22) | 1.297 (#46) | 1.297 (#46) | 1.297 (#46) | 1.297 (#46) |
| GenePert | k-shot | — | 1.181 (#43) | 0.991 (#29) | 0.830 (#26) | 0.696 (#21) |
| Geneformer-104M-ridge | frozen | 1.196 (#21) | 1.196 (#44) | 1.196 (#45) | 1.196 (#45) | 1.196 (#45) |
| Geneformer-104M-ridge | k-shot | — | 1.114 (#37) | 0.968 (#28) | 0.825 (#24) | 0.674 (#19) |
| Geneformer-v2-ridge | frozen | 0.796 (#1) | 0.796 (#1) | 0.796 (#1) | 0.796 (#17) | 0.796 (#24) |
| Geneformer-v2-ridge | k-shot | — | 1.076 (#28) | 0.912 (#20) | 0.781 (#9) | 0.640 (#8) |
| MID | frozen | 1.000 (#11) | 1.000 (#11) | 1.000 (#31) | 1.000 (#34) | 1.000 (#34) |
| MID | k-shot | — | 1.056 (#16) | 0.895 (#9) | 0.775 (#2) | 0.638 (#1) |
| MIN | frozen | 1.117 (#18) | 1.117 (#38) | 1.117 (#42) | 1.117 (#42) | 1.117 (#42) |
| MIN | k-shot | — | 1.063 (#20) | 0.890 (#8) | 0.774 (#1) | 0.638 (#1) |
| NG-MC | frozen | 1.109 (#17) | 1.109 (#36) | 1.109 (#41) | 1.109 (#41) | 1.109 (#41) |
| NG-MC | k-shot | — | 1.074 (#26) | 0.904 (#12) | 0.777 (#4) | 0.642 (#10) |
| NetProp | frozen | 1.000 (#11) | 1.000 (#11) | 1.000 (#31) | 1.000 (#34) | 1.000 (#34) |
| NetProp | k-shot | — | 1.000 (#11) | 1.000 (#31) | 1.000 (#34) | 1.000 (#34) |
| Opal-v1-API-K562 | frozen | 1.000 (#11) | 1.000 (#11) | 1.000 (#31) | 1.000 (#34) | 1.000 (#34) |
| Opal-v1-API-K562 | k-shot | — | 1.058 (#18) | 0.897 (#10) | 0.777 (#4) | 0.639 (#6) |
| Singles-ridge | frozen | 1.011 (#14) | 1.011 (#15) | 1.011 (#36) | 1.011 (#38) | 1.011 (#38) |
| Singles-ridge | k-shot | — | 1.062 (#19) | 0.909 (#15) | 0.780 (#8) | 0.638 (#1) |
| UCE-33L-ridge | frozen | 0.796 (#1) | 0.796 (#1) | 0.796 (#1) | 0.796 (#17) | 0.796 (#24) |
| UCE-33L-ridge | k-shot | — | 1.064 (#23) | 0.910 (#18) | 0.781 (#9) | 0.640 (#8) |
| scBIG-module-ridge | frozen | 0.999 (#10) | 0.999 (#10) | 0.999 (#30) | 0.999 (#33) | 0.999 (#33) |
| scBIG-module-ridge | k-shot | — | 1.090 (#32) | 0.911 (#19) | 0.779 (#6) | 0.644 (#11) |
| scFoundation-ridge | frozen | 0.797 (#3) | 0.797 (#3) | 0.797 (#3) | 0.797 (#19) | 0.797 (#26) |
| scFoundation-ridge | k-shot | — | 1.063 (#20) | 0.909 (#15) | 0.779 (#6) | 0.639 (#6) |
| scGPT-PCA-ridge | frozen | 1.145 (#19) | 1.145 (#40) | 1.145 (#43) | 1.145 (#43) | 1.145 (#43) |
| scGPT-PCA-ridge | k-shot | — | 1.072 (#25) | 0.909 (#15) | 0.783 (#12) | 0.648 (#15) |
| scGPT-human-ridge | frozen | 0.819 (#5) | 0.819 (#5) | 0.819 (#5) | 0.819 (#22) | 0.819 (#28) |
| scGPT-human-ridge | k-shot | — | 1.079 (#30) | 0.916 (#21) | 0.789 (#16) | 0.645 (#13) |
| scGPT-pancancer-ridge | frozen | 0.820 (#6) | 0.820 (#6) | 0.820 (#6) | 0.820 (#23) | 0.820 (#29) |
| scGPT-pancancer-ridge | k-shot | — | 1.075 (#27) | 0.923 (#24) | 0.783 (#12) | 0.646 (#14) |
| scPRINT-ridge | frozen | 0.878 (#7) | 0.878 (#7) | 0.878 (#7) | 0.878 (#29) | 0.878 (#30) |
| scPRINT-ridge | k-shot | — | 1.093 (#33) | 0.935 (#25) | 0.807 (#20) | 0.655 (#17) |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

## Held-out genes and strong interactions

These supplemental evaluations use the frozen registered configurations on rebuilt development with 20 calibration pairs per fold or lab. Task b excludes both held-out genes from in-lab training and calibration. Task c ranks strong-negative interactions by ADD minus predicted growth. The [registration](supplemental-registration.json) defines both protocols.

### Held-out genes

Noise ceiling (replicate MSE / MID). Unavailable for this aggregation.

| Method | Point rank | MSE / MID | Labs |
| --- | ---: | ---: | ---: |
| scBIG-module-ridge | 1 | 0.548 | 13 |
| scGPT-human-ridge | 2 | 0.565 | 13 |
| scGPT-pancancer-ridge | 3 | 0.567 | 13 |
| ESM2-ridge | 4 | 0.568 | 13 |
| Singles-ridge | 5 | 0.572 | 13 |
| scPRINT-ridge | 6 | 0.574 | 13 |
| MIN | 7 | 0.578 | 13 |
| GEARS-fitness | 8 | 0.580 | 13 |
| FS_LIN5_lam | 9 | 0.584 | 13 |
| MID | 9 | 0.584 | 13 |
| Opal-v1-API-K562 | 9 | 0.584 | 13 |
| UCE-33L-ridge | 12 | 0.586 | 13 |
| Geneformer-v2-ridge | 13 | 0.587 | 13 |
| GenePT-ridge | 14 | 0.593 | 13 |
| scFoundation-ridge | 15 | 0.595 | 13 |
| GeneCompass-ridge | 16 | 0.597 | 13 |
| ADD | 17 | 0.599 | 13 |
| AE-Linear | 18 | 0.603 | 13 |
| GenePert | 19 | 0.634 | 13 |
| DeKegel-RF | 20 | 0.644 | 13 |
| Geneformer-104M-ridge | 21 | 0.657 | 13 |
| scGPT-PCA-ridge | 22 | 0.674 | 13 |
| NG-MC | 23 | 0.771 | 13 |
| NetProp | 24 | 1.000 | 13 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

### Strong-negative interactions

Noise ceiling (replicate MSE / MID). Unavailable for this aggregation.

| Method | Point rank | Median AUROC | Labs |
| --- | ---: | ---: | ---: |
| GEARS-fitness | 1 | 0.735 | 17 |
| Geneformer-104M-ridge | 2 | 0.676 | 17 |
| NetProp | 3 | 0.663 | 17 |
| scGPT-PCA-ridge | 4 | 0.654 | 17 |
| ESM2-ridge | 5 | 0.650 | 17 |
| MIN | 5 | 0.650 | 17 |
| GenePT-ridge | 5 | 0.650 | 17 |
| AE-Linear | 8 | 0.646 | 17 |
| MID | 9 | 0.640 | 17 |
| Opal-v1-API-K562 | 9 | 0.640 | 17 |
| scBIG-module-ridge | 11 | 0.638 | 17 |
| NG-MC | 11 | 0.638 | 17 |
| FS_LIN5_lam | 13 | 0.636 | 17 |
| scPRINT-ridge | 14 | 0.632 | 17 |
| ADD | 15 | 0.629 | 17 |
| GeneCompass-ridge | 16 | 0.626 | 17 |
| Singles-ridge | 17 | 0.623 | 17 |
| scGPT-human-ridge | 18 | 0.621 | 17 |
| GenePert | 19 | 0.620 | 17 |
| UCE-33L-ridge | 20 | 0.618 | 17 |
| scFoundation-ridge | 21 | 0.617 | 17 |
| DeKegel-RF | 22 | 0.605 | 17 |
| Geneformer-v2-ridge | 23 | 0.584 | 17 |
| scGPT-pancancer-ridge | 24 | 0.570 | 17 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

Task b uses the MID fallback for Opal because its fixed checkpoint has no verified fold-specific training roster. Its k-shot correction uses eligible calibration pairs. The nine embedding heads fit their point estimates on the eligible fold and omit the second-lab interval reference.

24 methods completed the original supplemental evaluation. The [supplemental receipts](supplemental-results.json) include attempt times and failures.

## Run status by model

The [archived amendments](external-receipts.zip) document the registered roster and attempts.

| Model | Rebuilt development | Locked test | SHEN26 |
| --- | --- | --- | --- |
| ADD | Scored | Scored | Scored |
| MIN | Scored | Scored | Scored |
| MID | Scored | Scored | Scored |
| FS_LIN5_lam | Scored | Scored | Scored |
| AE-Linear | Scored | Scored | Scored |
| GenePert | Scored | Scored | Scored |
| Geneformer-104M-ridge | Scored | Scored | Scored |
| scGPT-PCA-ridge | Scored | Scored | Scored |
| GEARS-fitness | Scored | Scored | Scored |
| NG-MC | Scored | Scored | Scored |
| DeKegel-RF | Scored | Scored | Scored |
| NetProp | Scored | Scored | Scored |
| scBIG-module-ridge | Scored | Scored | Scored |
| Singles-ridge | Scored | Scored | Scored |
| GenePT-ridge | Scored | Scored | Scored |
| ESM2-ridge | Scored | Scored | Scored |
| Geneformer-v2-ridge | Scored | Scored | Scored |
| scGPT-human-ridge | Scored | Scored | Scored |
| scGPT-pancancer-ridge | Scored | Scored | Scored |
| GeneCompass-ridge | Scored | Scored | Scored |
| UCE-33L-ridge | Scored | Scored | Scored |
| scFoundation-ridge | Scored | Scored | Scored |
| scPRINT-ridge | Scored | Scored | Scored |
| Opal-v1-API-K562 | Scored | Scored | Scored |
| SCimilarity-ridge | Scored | Scored | Scored |
| CellGemma-A-token (embedding baseline) | Scored | Scored | Scored |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

## Registered development footprint

Footprints use one CPU thread. The byte count covers the embedding or pretrained files used by the scorer. Training CPU time sums the development-fold fits. Inference timing includes target calibration. GenePert and Opal cache frozen predictions in the repeated-draw report.

| Model | Fitted + target params | Embedding MiB | Peak MiB | Train CPU s | CPU s / 1k | Hardware |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| ADD | 0 + 6 | 0.00 | 557.59 | 0.484 | 0.00006 | Intel Core i7-14700K |
| MIN | 0 + 6 | 0.00 | 558.55 | 0.422 | 0.00007 | Intel Core i7-14700K |
| MID | 0 + 6 | 0.00 | 558.13 | 0.516 | 0.00006 | Intel Core i7-14700K |
| FS_LIN5_lam | 0 + 6 | 0.00 | 558.29 | 0.422 | 0.00006 | Intel Core i7-14700K |
| AE-Linear | 99904 + 6 | 98.84 | 791.33 | 21.297 | 0.00077 | Intel Core i7-14700K |
| GenePert | 3072 + 6 | 98.84 | 2334.18 | 125.156 | 0.00056 | Intel Core i7-14700K |
| Geneformer-104M-ridge | 13088 + 6 | 54.43 | 686.70 | 7.109 | 0.00043 | Intel Core i7-14700K |
| scGPT-PCA-ridge | 8736 + 6 | 34.95 | 666.01 | 5.828 | 0.00043 | Intel Core i7-14700K |
| GEARS-fitness | 69449 + 6 | 0.00 | 1211.15 | 217.984 | 0.00039 | Intel Core i7-14700K |
| NG-MC | 138128 + 6 | 0.00 | 641.63 | 133.375 | 0.00031 | Intel Core i7-14700K |
| DeKegel-RF | 19679 + 6 | 0.00 | 705.08 | 79.031 | 0.00502 | Intel Core i7-14700K |
| NetProp | 0 + 0 | 0.00 | 567.59 | 0.438 | 0.00183 | Intel Core i7-14700K |
| scBIG-module-ridge | 159 + 6 | 0.00 | 632.45 | 2.688 | 0.00016 | Intel Core i7-14700K |
| Singles-ridge | 6 + 6 | 0.00 | 559.36 | 1.109 | 0.00008 | Intel Core i7-14700K |
| GenePT-ridge | 39 + 6 | 3.74 | 714.34 | 3.234 | 0.00049 | Intel Core i7-14700K |
| ESM2-ridge | 39 + 6 | 1.18 | 690.54 | 2.609 | 0.00052 | Intel Core i7-14700K |
| Geneformer-v2-ridge | 39 + 6 | 81.55 | 693.59 | 3.078 | 0.00051 | Intel Core i7-14700K |
| scGPT-human-ridge | 39 + 6 | 34.88 | 691.59 | 2.984 | 0.00055 | Intel Core i7-14700K |
| scGPT-pancancer-ridge | 39 + 6 | 34.51 | 691.89 | 3.016 | 0.00057 | Intel Core i7-14700K |
| GeneCompass-ridge | 39 + 6 | 45.08 | 692.88 | 2.906 | 0.00051 | Intel Core i7-14700K |
| UCE-33L-ridge | 39 + 6 | 85.57 | 690.81 | 3.172 | 0.00053 | Intel Core i7-14700K |
| scFoundation-ridge | 39 + 6 | 51.72 | 692.50 | 3.031 | 0.00048 | Intel Core i7-14700K |
| scPRINT-ridge | 39 + 6 | 18.11 | 691.91 | 2.750 | 0.00049 | Intel Core i7-14700K |
| Opal-v1-API-K562 | 91809 + 6 | 0.63 | 1071.80 | 1.531 | 0.00035 | Intel Core i7-14700K |
| SCimilarity-ridge | 17440 + 6 | 112.00 | 750.58 | 6.703 | 0.00032 | Intel Core i7-14700K |
| CellGemma-A-token (embedding baseline) | 43554 + 6 | 14744.89 | 803.91 | 9.641 | 0.00034 | Intel Core i7-14700K |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

scBIG-module-ridge transfers a module representation into a scalar readout.

## Rank agreement across tracks

| Cohort | Track and k | Track and k | Common methods | Kendall τ-b |
| --- | --- | --- | ---: | ---: |
| registered | dev/0 | fresh/0 | 25 | 0.030 |
| registered | dev/0 | test/0 | 25 | 0.538 |
| registered | dev/5 | fresh/5 | 51 | -0.084 |
| registered | dev/5 | test/5 | 51 | 0.733 |
| registered | dev/10 | fresh/10 | 51 | -0.133 |
| registered | dev/10 | test/10 | 51 | 0.807 |
| registered | dev/20 | fresh/20 | 51 | 0.004 |
| registered | dev/20 | test/20 | 51 | 0.821 |
| registered | dev/50 | fresh/50 | 51 | 0.541 |
| registered | dev/50 | test/50 | 51 | 0.838 |
| registered | fresh/0 | test/0 | 25 | -0.030 |
| registered | fresh/5 | test/5 | 51 | -0.210 |
| registered | fresh/10 | test/10 | 51 | -0.163 |
| registered | fresh/20 | test/20 | 51 | -0.040 |
| registered | fresh/50 | test/50 | 51 | 0.505 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

## Historical (not the official ranking)

The shipped pilot selected and reported on the same historically normalized development folds. The archived runs used an earlier cohort. NET_MLP and NET_ATT training code is unavailable in this checkout.

### Shipped pilot status

| Model | Shipped pilot |
| --- | --- |
| ADD | Scored |
| MIN | Scored |
| MID | Scored |
| FS_LIN5_lam | Scored |
| AE-Linear | Scored |
| GenePert | Scored |
| Geneformer-104M-ridge | Scored |
| scGPT-PCA-ridge | Scored |
| GEARS-fitness | Scored |
| NG-MC | Scored |
| DeKegel-RF | Scored |
| NetProp | Scored |
| scBIG-module-ridge | Scored |
| Singles-ridge | Scored |
| GenePT-ridge | Scored |
| ESM2-ridge | Scored |
| Geneformer-v2-ridge | Scored |
| scGPT-human-ridge | Scored |
| scGPT-pancancer-ridge | Scored |
| GeneCompass-ridge | Scored |
| UCE-33L-ridge | Scored |
| scFoundation-ridge | Scored |
| scPRINT-ridge | Scored |
| Opal-v1-API-K562 | Scored |
| SCimilarity-ridge | Pending |
| CellGemma-A-token (embedding baseline) | Pending |

### Shipped development pilot

#### Development, k = 0

16 labs, 16 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| MID | 1 | 1.000 [1.000, 1.000] |  |
| NetProp | 1 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | 3 | 1.008 [0.999, 1.019] | indistinguishable |
| MIN | 4 | 1.199 [0.881, 1.659] | indistinguishable |
| ADD | 5 | 1.357 [1.049, 1.746] | indistinguishable |
| Singles-ridge | 6 | 1.665 [1.166, 2.544] | indistinguishable |
| scFoundation-ridge | 7 | 1.689 [1.206, 2.336] | indistinguishable |
| Geneformer-104M-ridge | 8 | 1.700 [1.263, 2.239] | indistinguishable |
| UCE-33L-ridge | 9 | 1.719 [1.226, 2.388] | indistinguishable |
| ESM2-ridge | 10 | 1.725 [1.330, 2.279] | indistinguishable |
| GeneCompass-ridge | 11 | 1.738 [1.251, 2.383] | indistinguishable |
| NG-MC | 12 | 1.740 [1.179, 2.677] | indistinguishable |
| scBIG-module-ridge | 13 | 1.745 [1.208, 2.707] | indistinguishable |
| scGPT-human-ridge | 14 | 1.773 [1.271, 2.448] | indistinguishable |
| Geneformer-v2-ridge | 15 | 1.801 [1.308, 2.486] | indistinguishable |
| scGPT-pancancer-ridge | 16 | 1.803 [1.275, 2.520] | indistinguishable |
| scGPT-PCA-ridge | 17 | 1.862 [1.334, 2.591] | indistinguishable |
| GEARS-fitness | 18 | 1.877 [1.243, 3.002] | indistinguishable |
| scPRINT-ridge | 19 | 1.881 [1.362, 2.650] | indistinguishable |
| GenePT-ridge | 20 | 1.908 [1.407, 2.615] | indistinguishable |
| AE-Linear | 21 | 1.940 [1.367, 2.721] | indistinguishable |
| GenePert | 22 | 2.565 [1.638, 4.012] | indistinguishable |
| DeKegel-RF | 23 | 2.760 [1.628, 4.620] | indistinguishable |

#### Development, k = 5

16 labs, 16 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| MID | k-shot | 1 | 0.749 [0.462, 1.112] |  |
| Opal-v1-API-K562 | k-shot | 2 | 0.760 [0.465, 1.125] | indistinguishable |
| ADD | k-shot | 3 | 0.764 [0.449, 1.152] | indistinguishable |
| Singles-ridge | k-shot | 4 | 0.814 [0.530, 1.176] | indistinguishable |
| MIN | k-shot | 5 | 0.835 [0.552, 1.201] | indistinguishable |
| UCE-33L-ridge | k-shot | 6 | 0.864 [0.570, 1.248] | indistinguishable |
| scFoundation-ridge | k-shot | 6 | 0.864 [0.568, 1.235] | indistinguishable |
| FS_LIN5_lam | k-shot | 8 | 0.910 [0.596, 1.346] | indistinguishable |
| scBIG-module-ridge | k-shot | 9 | 0.953 [0.671, 1.302] | indistinguishable |
| GeneCompass-ridge | k-shot | 10 | 0.969 [0.680, 1.347] |  |
| scGPT-human-ridge | k-shot | 11 | 0.976 [0.663, 1.405] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 12 | 0.982 [0.675, 1.400] |  |
| scGPT-pancancer-ridge | k-shot | 13 | 0.999 [0.681, 1.414] | indistinguishable |
| NetProp | k-shot | 13 | 0.999 [0.997, 1.000] | indistinguishable |
| MID | frozen | 15 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 15 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | frozen | 17 | 1.008 [0.999, 1.019] | indistinguishable |
| scPRINT-ridge | k-shot | 18 | 1.103 [0.737, 1.616] | indistinguishable |
| ESM2-ridge | k-shot | 19 | 1.112 [0.778, 1.566] |  |
| GenePT-ridge | k-shot | 20 | 1.192 [0.852, 1.646] |  |
| MIN | frozen | 21 | 1.200 [0.881, 1.660] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 22 | 1.257 [0.910, 1.723] | indistinguishable |
| NG-MC | k-shot | 23 | 1.259 [0.835, 2.016] | indistinguishable |
| ADD | frozen | 24 | 1.357 [1.049, 1.746] | indistinguishable |
| AE-Linear | k-shot | 25 | 1.489 [1.076, 2.135] |  |
| scGPT-PCA-ridge | k-shot | 26 | 1.524 [1.125, 2.110] | indistinguishable |
| Singles-ridge | frozen | 27 | 1.665 [1.166, 2.543] | indistinguishable |
| scFoundation-ridge | frozen | 28 | 1.688 [1.206, 2.337] | indistinguishable |
| Geneformer-104M-ridge | frozen | 29 | 1.699 [1.263, 2.238] | indistinguishable |
| UCE-33L-ridge | frozen | 30 | 1.719 [1.225, 2.387] | indistinguishable |
| ESM2-ridge | frozen | 31 | 1.725 [1.330, 2.279] | indistinguishable |
| GeneCompass-ridge | frozen | 32 | 1.738 [1.250, 2.382] | indistinguishable |
| NG-MC | frozen | 33 | 1.740 [1.180, 2.674] | indistinguishable |
| scBIG-module-ridge | frozen | 34 | 1.744 [1.207, 2.706] | indistinguishable |
| scGPT-human-ridge | frozen | 35 | 1.772 [1.271, 2.448] | indistinguishable |
| GEARS-fitness | k-shot | 36 | 1.775 [1.235, 2.626] | indistinguishable |
| Geneformer-v2-ridge | frozen | 37 | 1.801 [1.308, 2.486] | indistinguishable |
| scGPT-pancancer-ridge | frozen | 38 | 1.802 [1.275, 2.520] | indistinguishable |
| scGPT-PCA-ridge | frozen | 39 | 1.862 [1.335, 2.590] | indistinguishable |
| GEARS-fitness | frozen | 40 | 1.877 [1.243, 3.002] | indistinguishable |
| scPRINT-ridge | frozen | 41 | 1.881 [1.362, 2.649] | indistinguishable |
| GenePT-ridge | frozen | 42 | 1.909 [1.408, 2.615] | indistinguishable |
| AE-Linear | frozen | 43 | 1.941 [1.367, 2.722] | indistinguishable |
| DeKegel-RF | k-shot | 44 | 1.985 [1.298, 3.062] | indistinguishable |
| GenePert | k-shot | 45 | 2.119 [1.464, 3.229] | indistinguishable |
| GenePert | frozen | 46 | 2.564 [1.638, 4.010] | indistinguishable |
| DeKegel-RF | frozen | 47 | 2.760 [1.628, 4.618] | indistinguishable |

#### Development, k = 10

16 labs, 16 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| ADD | k-shot | 1 | 0.600 [0.349, 0.878] |  |
| MID | k-shot | 2 | 0.608 [0.368, 0.881] | indistinguishable |
| Singles-ridge | k-shot | 3 | 0.613 [0.366, 0.886] | indistinguishable |
| Opal-v1-API-K562 | k-shot | 4 | 0.623 [0.374, 0.906] | indistinguishable |
| MIN | k-shot | 5 | 0.645 [0.409, 0.923] | indistinguishable |
| UCE-33L-ridge | k-shot | 6 | 0.656 [0.415, 0.918] | indistinguishable |
| scFoundation-ridge | k-shot | 7 | 0.658 [0.407, 0.930] | indistinguishable |
| FS_LIN5_lam | k-shot | 8 | 0.660 [0.416, 0.953] | indistinguishable |
| scBIG-module-ridge | k-shot | 9 | 0.750 [0.527, 0.996] | indistinguishable |
| GeneCompass-ridge | k-shot | 10 | 0.751 [0.497, 1.060] | indistinguishable |
| scGPT-human-ridge | k-shot | 11 | 0.765 [0.509, 1.088] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 12 | 0.769 [0.512, 1.087] |  |
| scGPT-pancancer-ridge | k-shot | 13 | 0.777 [0.513, 1.086] |  |
| scPRINT-ridge | k-shot | 14 | 0.850 [0.553, 1.250] |  |
| ESM2-ridge | k-shot | 15 | 0.875 [0.601, 1.228] | indistinguishable |
| GenePT-ridge | k-shot | 16 | 0.955 [0.668, 1.331] | indistinguishable |
| NetProp | k-shot | 17 | 0.997 [0.994, 1.000] | indistinguishable |
| MID | frozen | 18 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 18 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | frozen | 20 | 1.008 [0.999, 1.019] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 21 | 1.032 [0.753, 1.408] |  |
| NG-MC | k-shot | 22 | 1.036 [0.704, 1.653] | indistinguishable |
| AE-Linear | k-shot | 23 | 1.177 [0.841, 1.702] | indistinguishable |
| MIN | frozen | 24 | 1.200 [0.881, 1.659] | indistinguishable |
| scGPT-PCA-ridge | k-shot | 25 | 1.282 [0.950, 1.798] |  |
| ADD | frozen | 26 | 1.357 [1.050, 1.745] | indistinguishable |
| GEARS-fitness | k-shot | 27 | 1.461 [1.036, 2.183] | indistinguishable |
| Singles-ridge | frozen | 28 | 1.665 [1.166, 2.544] | indistinguishable |
| scFoundation-ridge | frozen | 29 | 1.688 [1.205, 2.336] | indistinguishable |
| Geneformer-104M-ridge | frozen | 30 | 1.699 [1.263, 2.239] | indistinguishable |
| UCE-33L-ridge | frozen | 31 | 1.719 [1.225, 2.389] | indistinguishable |
| DeKegel-RF | k-shot | 32 | 1.721 [1.148, 2.665] | indistinguishable |
| ESM2-ridge | frozen | 33 | 1.726 [1.330, 2.279] | indistinguishable |
| GenePert | k-shot | 34 | 1.728 [1.174, 2.707] |  |
| GeneCompass-ridge | frozen | 35 | 1.738 [1.250, 2.383] | indistinguishable |
| NG-MC | frozen | 36 | 1.741 [1.181, 2.679] | indistinguishable |
| scBIG-module-ridge | frozen | 37 | 1.745 [1.207, 2.708] | indistinguishable |
| scGPT-human-ridge | frozen | 38 | 1.772 [1.271, 2.448] | indistinguishable |
| Geneformer-v2-ridge | frozen | 39 | 1.801 [1.307, 2.486] | indistinguishable |
| scGPT-pancancer-ridge | frozen | 40 | 1.803 [1.275, 2.521] | indistinguishable |
| scGPT-PCA-ridge | frozen | 41 | 1.862 [1.333, 2.591] | indistinguishable |
| GEARS-fitness | frozen | 42 | 1.876 [1.243, 3.001] | indistinguishable |
| scPRINT-ridge | frozen | 43 | 1.881 [1.362, 2.651] | indistinguishable |
| GenePT-ridge | frozen | 44 | 1.908 [1.408, 2.614] | indistinguishable |
| AE-Linear | frozen | 45 | 1.941 [1.367, 2.722] | indistinguishable |
| GenePert | frozen | 46 | 2.565 [1.638, 4.015] | indistinguishable |
| DeKegel-RF | frozen | 47 | 2.761 [1.629, 4.623] | indistinguishable |

#### Development, k = 20

16 labs, 16 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| MID | k-shot | 1 | 0.477 [0.284, 0.708] |  |
| ADD | k-shot | 2 | 0.478 [0.283, 0.709] | indistinguishable |
| Singles-ridge | k-shot | 3 | 0.484 [0.288, 0.715] | indistinguishable |
| MIN | k-shot | 4 | 0.485 [0.292, 0.715] | indistinguishable |
| Opal-v1-API-K562 | k-shot | 5 | 0.489 [0.289, 0.727] | indistinguishable |
| FS_LIN5_lam | k-shot | 6 | 0.492 [0.300, 0.722] | indistinguishable |
| UCE-33L-ridge | k-shot | 7 | 0.519 [0.326, 0.745] | indistinguishable |
| scFoundation-ridge | k-shot | 8 | 0.526 [0.320, 0.764] | indistinguishable |
| scBIG-module-ridge | k-shot | 9 | 0.596 [0.419, 0.809] | indistinguishable |
| GeneCompass-ridge | k-shot | 10 | 0.599 [0.399, 0.862] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 11 | 0.609 [0.400, 0.889] | indistinguishable |
| scGPT-human-ridge | k-shot | 12 | 0.611 [0.406, 0.900] | indistinguishable |
| scGPT-pancancer-ridge | k-shot | 13 | 0.623 [0.411, 0.900] | indistinguishable |
| scPRINT-ridge | k-shot | 14 | 0.686 [0.441, 1.050] | indistinguishable |
| ESM2-ridge | k-shot | 15 | 0.712 [0.483, 1.038] |  |
| GenePT-ridge | k-shot | 16 | 0.770 [0.527, 1.112] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 17 | 0.823 [0.577, 1.175] |  |
| NG-MC | k-shot | 18 | 0.858 [0.553, 1.454] |  |
| AE-Linear | k-shot | 19 | 0.959 [0.662, 1.439] |  |
| NetProp | k-shot | 20 | 0.995 [0.987, 0.999] | indistinguishable |
| MID | frozen | 21 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 21 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | frozen | 23 | 1.008 [0.999, 1.019] | indistinguishable |
| scGPT-PCA-ridge | k-shot | 24 | 1.037 [0.730, 1.526] | indistinguishable |
| MIN | frozen | 25 | 1.199 [0.881, 1.659] | indistinguishable |
| GEARS-fitness | k-shot | 26 | 1.216 [0.808, 1.915] | indistinguishable |
| ADD | frozen | 27 | 1.357 [1.050, 1.746] | indistinguishable |
| GenePert | k-shot | 28 | 1.421 [0.927, 2.285] |  |
| DeKegel-RF | k-shot | 29 | 1.426 [0.932, 2.251] | indistinguishable |
| Singles-ridge | frozen | 30 | 1.665 [1.166, 2.544] | indistinguishable |
| scFoundation-ridge | frozen | 31 | 1.688 [1.205, 2.333] |  |
| Geneformer-104M-ridge | frozen | 32 | 1.700 [1.263, 2.240] |  |
| UCE-33L-ridge | frozen | 33 | 1.718 [1.225, 2.387] |  |
| ESM2-ridge | frozen | 34 | 1.725 [1.330, 2.276] | indistinguishable |
| NG-MC | frozen | 35 | 1.738 [1.180, 2.679] |  |
| GeneCompass-ridge | frozen | 35 | 1.738 [1.251, 2.382] |  |
| scBIG-module-ridge | frozen | 37 | 1.743 [1.207, 2.707] | indistinguishable |
| scGPT-human-ridge | frozen | 38 | 1.772 [1.272, 2.447] |  |
| Geneformer-v2-ridge | frozen | 39 | 1.801 [1.309, 2.484] |  |
| scGPT-pancancer-ridge | frozen | 40 | 1.802 [1.274, 2.519] | indistinguishable |
| scGPT-PCA-ridge | frozen | 41 | 1.862 [1.332, 2.591] |  |
| GEARS-fitness | frozen | 42 | 1.876 [1.242, 2.999] | indistinguishable |
| scPRINT-ridge | frozen | 43 | 1.881 [1.362, 2.651] | indistinguishable |
| GenePT-ridge | frozen | 44 | 1.908 [1.408, 2.612] |  |
| AE-Linear | frozen | 45 | 1.939 [1.366, 2.721] |  |
| GenePert | frozen | 46 | 2.563 [1.634, 4.013] |  |
| DeKegel-RF | frozen | 47 | 2.763 [1.628, 4.625] |  |

#### Development, k = 50

16 labs, 16 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| ADD | k-shot | 1 | 0.410 [0.239, 0.618] |  |
| Singles-ridge | k-shot | 2 | 0.411 [0.241, 0.619] | indistinguishable |
| MID | k-shot | 2 | 0.411 [0.241, 0.619] | indistinguishable |
| MIN | k-shot | 4 | 0.415 [0.245, 0.622] | indistinguishable |
| FS_LIN5_lam | k-shot | 5 | 0.416 [0.248, 0.623] | indistinguishable |
| Opal-v1-API-K562 | k-shot | 6 | 0.427 [0.249, 0.644] | indistinguishable |
| UCE-33L-ridge | k-shot | 7 | 0.447 [0.276, 0.647] | indistinguishable |
| scFoundation-ridge | k-shot | 8 | 0.449 [0.269, 0.661] | indistinguishable |
| GeneCompass-ridge | k-shot | 9 | 0.515 [0.344, 0.741] |  |
| scBIG-module-ridge | k-shot | 10 | 0.517 [0.362, 0.703] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 11 | 0.523 [0.340, 0.767] | indistinguishable |
| scGPT-human-ridge | k-shot | 12 | 0.524 [0.343, 0.778] | indistinguishable |
| scGPT-pancancer-ridge | k-shot | 13 | 0.540 [0.354, 0.786] | indistinguishable |
| scPRINT-ridge | k-shot | 14 | 0.595 [0.380, 0.912] |  |
| ESM2-ridge | k-shot | 15 | 0.608 [0.411, 0.892] | indistinguishable |
| GenePT-ridge | k-shot | 16 | 0.667 [0.456, 0.965] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 17 | 0.716 [0.498, 1.030] |  |
| NG-MC | k-shot | 18 | 0.755 [0.487, 1.280] |  |
| AE-Linear | k-shot | 19 | 0.837 [0.569, 1.261] |  |
| scGPT-PCA-ridge | k-shot | 20 | 0.900 [0.626, 1.334] |  |
| NetProp | k-shot | 21 | 0.988 [0.970, 0.998] |  |
| MID | frozen | 22 | 1.000 [1.000, 1.000] |  |
| NetProp | frozen | 22 | 1.000 [1.000, 1.000] |  |
| Opal-v1-API-K562 | frozen | 24 | 1.008 [0.999, 1.020] |  |
| GEARS-fitness | k-shot | 25 | 1.067 [0.704, 1.689] | indistinguishable |
| MIN | frozen | 26 | 1.198 [0.881, 1.658] |  |
| GenePert | k-shot | 27 | 1.255 [0.808, 2.037] |  |
| DeKegel-RF | k-shot | 28 | 1.288 [0.825, 2.072] |  |
| ADD | frozen | 29 | 1.357 [1.050, 1.745] |  |
| Singles-ridge | frozen | 30 | 1.666 [1.167, 2.546] |  |
| scFoundation-ridge | frozen | 31 | 1.689 [1.206, 2.337] |  |
| Geneformer-104M-ridge | frozen | 32 | 1.700 [1.264, 2.238] |  |
| UCE-33L-ridge | frozen | 33 | 1.719 [1.226, 2.389] |  |
| ESM2-ridge | frozen | 34 | 1.726 [1.332, 2.279] |  |
| NG-MC | frozen | 35 | 1.736 [1.180, 2.660] |  |
| GeneCompass-ridge | frozen | 36 | 1.739 [1.251, 2.382] |  |
| scBIG-module-ridge | frozen | 37 | 1.746 [1.209, 2.709] |  |
| scGPT-human-ridge | frozen | 38 | 1.773 [1.272, 2.450] |  |
| Geneformer-v2-ridge | frozen | 39 | 1.801 [1.308, 2.487] |  |
| scGPT-pancancer-ridge | frozen | 40 | 1.803 [1.276, 2.521] |  |
| scGPT-PCA-ridge | frozen | 41 | 1.864 [1.337, 2.595] |  |
| GEARS-fitness | frozen | 42 | 1.878 [1.244, 3.002] | indistinguishable |
| scPRINT-ridge | frozen | 43 | 1.882 [1.364, 2.652] |  |
| GenePT-ridge | frozen | 44 | 1.909 [1.408, 2.615] |  |
| AE-Linear | frozen | 45 | 1.942 [1.368, 2.724] |  |
| GenePert | frozen | 46 | 2.569 [1.644, 4.015] |  |
| DeKegel-RF | frozen | 47 | 2.758 [1.628, 4.607] |  |

### Published historical rows

#### Development, k = 0

18 labs, 18 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| MID | 1 | 1.000 [1.000, 1.000] |  |
| GBM | 2 | 1.086 [0.807, 1.575] | indistinguishable |
| MIN | 3 | 1.135 [0.831, 1.598] | indistinguishable |
| ADD | 4 | 1.389 [1.094, 1.767] | indistinguishable |
| LIN5x | 5 | 1.564 [1.159, 2.274] | indistinguishable |
| EMB_Geneformer | 6 | 1.792 [1.329, 2.670] |  |
| EMB_scGPT | 7 | 1.840 [1.353, 2.709] |  |
| EMB_GenePT | 8 | 1.935 [1.481, 2.624] |  |
| GRAPH | 9 | 1.965 [1.461, 2.853] |  |
| MLP | 10 | 2.080 [1.362, 3.619] |  |

#### Development, k = 10

18 labs, 18 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| NET_ATT | 1 | 0.549 [0.434, 0.678] |  |
| NET_MLP | 2 | 0.586 [0.459, 0.737] | indistinguishable |
| FS_LIN5x | 3 | 0.660 [0.462, 0.901] | indistinguishable |
| FS_LIN5_lam | 4 | 0.661 [0.457, 0.911] | indistinguishable |
| FS_GBM | 5 | 0.670 [0.490, 0.907] | indistinguishable |
| FS_EMB_Geneformer | 6 | 0.710 [0.514, 0.968] | indistinguishable |
| FS_GRAPH | 7 | 0.715 [0.513, 0.980] | indistinguishable |
| FS_EMB_GenePT | 8 | 0.722 [0.528, 0.974] | indistinguishable |
| FS_EMB_scGPT | 9 | 0.727 [0.534, 0.986] | indistinguishable |
| FS_MLP | 10 | 0.752 [0.561, 1.017] |  |
| MID | 11 | 1.000 [1.000, 1.000] |  |
| MIN | 12 | 1.135 [0.831, 1.598] |  |
| ADD | 13 | 1.388 [1.094, 1.767] |  |

#### Development, k = 20

18 labs, 18 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| NET_ATT | 1 | 0.472 [0.344, 0.619] |  |
| NET_MLP | 2 | 0.505 [0.371, 0.667] | indistinguishable |
| FS_LIN5_lam | 3 | 0.507 [0.339, 0.710] | indistinguishable |
| FS_LIN5x | 4 | 0.513 [0.347, 0.714] | indistinguishable |
| FS_GBM | 5 | 0.523 [0.365, 0.718] | indistinguishable |
| FS_EMB_Geneformer | 6 | 0.562 [0.389, 0.775] |  |
| FS_GRAPH | 7 | 0.564 [0.388, 0.785] | indistinguishable |
| FS_EMB_scGPT | 8 | 0.569 [0.397, 0.782] |  |
| FS_EMB_GenePT | 9 | 0.590 [0.406, 0.819] |  |
| FS_MLP | 10 | 0.605 [0.413, 0.845] |  |
| MID | 11 | 1.000 [1.000, 1.000] |  |
| MIN | 12 | 1.135 [0.831, 1.597] |  |
| ADD | 13 | 1.388 [1.093, 1.768] |  |

#### Development, k = 50

18 labs, 18 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| NET_ATT | 1 | 0.410 [0.299, 0.541] |  |
| FS_LIN5_lam | 2 | 0.427 [0.281, 0.601] | indistinguishable |
| FS_GBM | 3 | 0.431 [0.296, 0.590] | indistinguishable |
| FS_MLP | 4 | 0.433 [0.285, 0.609] | indistinguishable |
| FS_LIN5x | 4 | 0.433 [0.287, 0.608] | indistinguishable |
| FS_GRAPH | 6 | 0.435 [0.284, 0.615] | indistinguishable |
| FS_EMB_GenePT | 7 | 0.436 [0.285, 0.618] | indistinguishable |
| NET_MLP | 8 | 0.438 [0.318, 0.582] | indistinguishable |
| FS_EMB_Geneformer | 8 | 0.438 [0.288, 0.617] | indistinguishable |
| FS_EMB_scGPT | 8 | 0.438 [0.286, 0.620] | indistinguishable |
| MID | 11 | 1.000 [1.000, 1.000] |  |
| MIN | 12 | 1.134 [0.830, 1.597] |  |
| ADD | 13 | 1.389 [1.095, 1.767] |  |

#### Locked test, k = 0

4 labs, 31 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| MID | 1 | 1.000 [1.000, 1.000] |  |
| GBM | 2 | 1.083 [0.832, 1.520] | indistinguishable |
| MIN | 3 | 1.172 [0.727, 2.094] | indistinguishable |
| ADD | 4 | 1.265 [0.604, 2.067] | indistinguishable |
| LIN5x | 5 | 1.604 [1.106, 2.340] | indistinguishable |
| GRAPH | 6 | 1.811 [1.172, 2.969] | indistinguishable |
| EMB_Geneformer | 7 | 1.889 [1.206, 3.176] | indistinguishable |
| EMB_scGPT | 8 | 1.951 [1.257, 3.241] | indistinguishable |
| EMB_GenePT | 9 | 1.993 [1.166, 3.681] | indistinguishable |
| MLP | 10 | 2.121 [1.055, 5.183] | indistinguishable |

#### Locked test, k = 10

4 labs, 31 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| NET_ATT | 1 | 0.515 [0.264, 0.797] |  |
| NET_MLP | 2 | 0.517 [0.264, 0.793] | indistinguishable |
| FS_LIN5x | 3 | 0.670 [0.360, 1.010] | indistinguishable |
| FS_LIN5_lam | 4 | 0.674 [0.375, 0.984] | indistinguishable |
| FS_GBM | 5 | 0.720 [0.393, 1.081] | indistinguishable |
| FS_GRAPH | 6 | 0.745 [0.370, 1.250] | indistinguishable |
| FS_EMB_scGPT | 7 | 0.758 [0.360, 1.319] | indistinguishable |
| FS_EMB_GenePT | 8 | 0.767 [0.375, 1.317] | indistinguishable |
| FS_EMB_Geneformer | 9 | 0.769 [0.379, 1.321] | indistinguishable |
| FS_MLP | 10 | 0.836 [0.408, 1.474] | indistinguishable |
| MID | 11 | 1.000 [1.000, 1.000] | indistinguishable |
| MIN | 12 | 1.172 [0.727, 2.095] | indistinguishable |
| ADD | 13 | 1.265 [0.604, 2.067] | indistinguishable |

#### Locked test, k = 20

4 labs, 31 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| NET_MLP | 1 | 0.424 [0.190, 0.698] |  |
| NET_ATT | 2 | 0.425 [0.189, 0.705] | indistinguishable |
| FS_LIN5x | 3 | 0.456 [0.210, 0.760] | indistinguishable |
| FS_LIN5_lam | 4 | 0.460 [0.211, 0.765] | indistinguishable |
| FS_GBM | 5 | 0.499 [0.216, 0.820] | indistinguishable |
| FS_GRAPH | 6 | 0.504 [0.219, 0.838] | indistinguishable |
| FS_EMB_Geneformer | 7 | 0.511 [0.219, 0.854] | indistinguishable |
| FS_EMB_GenePT | 8 | 0.513 [0.222, 0.856] | indistinguishable |
| FS_EMB_scGPT | 9 | 0.514 [0.221, 0.861] | indistinguishable |
| FS_MLP | 10 | 0.529 [0.236, 0.868] | indistinguishable |
| MID | 11 | 1.000 [1.000, 1.000] | indistinguishable |
| MIN | 12 | 1.172 [0.727, 2.094] | indistinguishable |
| ADD | 13 | 1.265 [0.604, 2.067] | indistinguishable |

#### Locked test, k = 50

4 labs, 31 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| NET_MLP | 1 | 0.381 [0.176, 0.629] |  |
| NET_ATT | 1 | 0.381 [0.176, 0.630] | indistinguishable |
| FS_LIN5_lam | 3 | 0.393 [0.181, 0.655] | indistinguishable |
| FS_LIN5x | 4 | 0.410 [0.183, 0.674] | indistinguishable |
| FS_GRAPH | 5 | 0.416 [0.184, 0.688] | indistinguishable |
| FS_EMB_scGPT | 6 | 0.417 [0.186, 0.688] | indistinguishable |
| FS_EMB_GenePT | 7 | 0.418 [0.186, 0.687] | indistinguishable |
| FS_EMB_Geneformer | 8 | 0.419 [0.188, 0.688] | indistinguishable |
| FS_GBM | 8 | 0.419 [0.187, 0.696] | indistinguishable |
| FS_MLP | 10 | 0.420 [0.189, 0.691] | indistinguishable |
| MID | 11 | 1.000 [1.000, 1.000] | indistinguishable |
| MIN | 12 | 1.172 [0.727, 2.094] | indistinguishable |
| ADD | 13 | 1.265 [0.604, 2.067] | indistinguishable |

#### Retrospective SHEN26, k = 0

1 labs, 2 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| MID | 1 | 1.000 [1.000, 1.000] |  |
| ADD | 2 | 1.028 [1.003, 1.054] | indistinguishable |
| MIN | 3 | 1.177 [1.170, 1.183] | indistinguishable |

#### Retrospective SHEN26, k = 5

1 labs, 2 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| MID | 1 | 1.000 [1.000, 1.000] |  |
| ADD | 2 | 1.028 [1.003, 1.055] | indistinguishable |
| MIN | 3 | 1.177 [1.170, 1.184] | indistinguishable |
| FS_LIN5_lam | 4 | 1.350 [1.155, 1.577] | indistinguishable |

#### Retrospective SHEN26, k = 20

1 labs, 2 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| MID | 1 | 1.000 [1.000, 1.000] |  |
| ADD | 2 | 1.029 [1.003, 1.055] | indistinguishable |
| FS_LIN5_lam | 3 | 1.046 [0.950, 1.151] | indistinguishable |
| MIN | 4 | 1.177 [1.170, 1.184] | indistinguishable |

### Rank agreement across tracks

| Cohort | Track and k | Track and k | Common methods | Kendall τ-b |
| --- | --- | --- | ---: | ---: |
| historical | dev/0 | fresh/0 | 3 | 0.333 |
| historical | dev/0 | test/0 | 10 | 0.867 |
| historical | dev/10 | test/10 | 13 | 0.897 |
| historical | dev/20 | fresh/20 | 4 | 0.000 |
| historical | dev/20 | test/20 | 13 | 0.897 |
| historical | dev/50 | test/50 | 13 | 0.513 |
| historical | fresh/0 | test/0 | 3 | 0.333 |
| historical | fresh/20 | test/20 | 4 | 0.000 |

<!-- end generated external comparison -->

The following tables are the historical release. Method generations, cohorts and calibration grids differ from the registered comparison.

Lower ratios mean lower error. Each ratio compares a method's MSE with MID. The scorer averages log ratios over draws, then cell lines within each lab, then labs, and exponentiates the result. Each lab has equal weight.

Rank intervals are 95% bootstrap intervals from 2,000 replicates with seed 0. Development resamples labs; the test and fresh tracks resample labs, then cell lines. "Units better than MID" counts labs on development and cell lines on test and fresh.

### Where the rows come from

- Unmarked methods are built-in baselines you can re-score with `opal-bench-score fewshot`.
- ³ marks cross-lab learners from the original run. Each had the same tuning budget, grouped four-fold cross-validation over training labs and a few-shot ridge head on [1, lo, hi, lo·hi, f] for FS_* methods. Their per-draw rows are published; their training code isn't included here.

### Measured baseline footprint

The few-shot footprint covers one end-to-end pass over shipped dev, locked test and fresh splits at each supported budget. Each auxiliary row covers one pass of its named task on the shipped data. Each method ran in a fresh CPU process with one BLAS thread on Windows 10 build 19045, Intel Core i7-14700K, Python 3.14.0, NumPy 2.3.5 and pandas 2.3.3. CPU seconds measure process user plus system time during imports, data loading, fitting or calibration, prediction and error computation. Peak RAM is the process peak working set in MiB. Both include scorer overhead.

Params count the fitted numeric prediction coefficients or lookup values in a single predictor, at the largest fit if the count varies. The count excludes normalizers, fixed formulas and discrete choices between fixed rules.

The measured `Opal-v1-API-K562` entry uses the official API and the pinned public checkpoint. Its footprint includes loading the growth bundle. The original cross-lab training pipelines are needed to reproduce the remaining entries. The two network parameter counts come from the original run.

Reproduce the footprint JSON with `python -X utf8 tools/measure_footprint.py --opal-v1 DIR --out leaderboard/footprint.json`. On Windows the profiling tool uses `psutil` for the peak working set. The Opal-v1-API-K562 runs used the public growth bundle's `horlbeck_K562` checkpoint and schema. Pass `--embedding-heads` with the locally supplied banks to include the embedding heads. Their measurements include bank loading, any projection and interval generation. Their parameter counts describe the fitted head, and the precomputed embeddings are inputs. Timings and RAM vary by host and run.

#### Few-shot

| Method | Params | Peak RAM (MiB) | CPU seconds |
|---|---|---|---|
| ADD | 0 | 379.13 | 9.516 |
| FS_LIN5_lam | 6 | 382.43 | 10.891 |
| MID | 0 | 381.38 | 8.047 |
| MIN | 0 | 380.61 | 7.875 |
| Opal-v1-API-K562 | 91,809 | 590.55 | 19.812 |
| GenePT-ridge | 39 | 489.02 | 50.047 |
| ESM2-ridge | 39 | 463.56 | 47.938 |
| Geneformer-v2-ridge | 39 | 467.43 | 47.953 |
| scGPT-human-ridge | 39 | 465.33 | 49.000 |
| scGPT-pancancer-ridge | 39 | 464.61 | 49.062 |
| GeneCompass-ridge | 39 | 464.89 | 45.734 |
| UCE-33L-ridge | 39 | 464.86 | 43.188 |
| scFoundation-ridge | 39 | 464.82 | 43.141 |
| scPRINT-ridge | 39 | 465.19 | 40.812 |

| Method | Params (recorded) |
|---|---|
| NET_ATT | 844,801 |
| NET_MLP | 582,657 |

The historical run recorded parameter counts for these two networks.

Only historical scores are available for `EMB_GenePT`, `EMB_Geneformer`, `EMB_scGPT`, `FS_EMB_GenePT`, `FS_EMB_Geneformer`, `FS_EMB_scGPT`, `FS_GBM`, `FS_GRAPH`, `FS_LIN5x`, `FS_MLP`, `GBM`, `GRAPH`, `LIN5x`, `MLP`.

#### Auxiliary baselines

| Task | Method | Params | Peak RAM (MiB) | CPU seconds |
|---|---|---|---|---|
| a | ADD | 0 | 258.85 | 1.594 |
| a | MIN | 0 | 257.90 | 1.516 |
| a | MID | 0 | 258.62 | 1.516 |
| a | LIN5 | 6 | 258.74 | 2.859 |
| a | BEST_RULE | 0 | 259.10 | 2.969 |
| a | ATLAS | 328,752 | 258.65 | 10.297 |
| a_fs20 | ADD | 0 | 258.91 | 2.328 |
| a_fs20 | MIN | 0 | 257.67 | 2.312 |
| a_fs20 | MID | 0 | 258.98 | 2.141 |
| a_fs20 | LIN5 | 6 | 259.24 | 2.812 |
| a_fs20 | BEST_RULE | 0 | 258.75 | 2.406 |
| a_fs20 | ATLAS | 328,752 | 258.15 | 7.359 |
| a_fs20 | FS_BEST_RULE | 0 | 221.41 | 1.594 |
| a_fs20 | FS_LIN5 | 6 | 222.36 | 1.562 |
| b | ADD | 0 | 213.79 | 1.562 |
| b | MIN | 0 | 212.61 | 1.531 |
| b | MID | 0 | 213.68 | 1.641 |
| b | LIN5 | 6 | 214.01 | 1.578 |
| b | BEST_RULE | 0 | 212.43 | 1.609 |
| b | ATLAS | 328,448 | 283.30 | 23.797 |
| c | RULE_ADD_MINUS_MIN | 0 | 189.91 | 0.656 |
| c | LIN5 | 6 | 260.17 | 1.703 |
| c | BEST_RULE | 0 | 259.18 | 1.500 |
| c | ATLAS | 328,752 | 258.03 | 6.344 |

### Method names

ADD = sa + sb. MIN = min(sa, sb). MID = ½(ADD + MIN). FS_LIN5_lam fits a ridge with λ = 0.1 to the k target pairs, using [1, lo, hi, lo+hi, lo·hi, |hi−lo|].

LIN5x, GBM and MLP use singles, STRING and paralog features. EMB_* uses frozen GenePT, Geneformer or scGPT embeddings, while GRAPH uses GEARS-style STRING propagation. NET_ATT is an 844,801-parameter set-attention meta-learner; NET_MLP is a 582,657-parameter residual MLP.

The first tables show published results from the 22-lab benchmark. Ranks and intervals retain their original comparison sets. Equal displayed scores share the highest original rank among the tied entries. Shipped-data tables appear separately below. Run `opal-bench-score table leaderboard/rows.csv.gz` to recompute ranks over the displayed methods.

### Main track: few-shot held-out lab

#### Development: 18 labs, nested leave-one-lab-out, 20 draws

##### k = 0

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| MID | 1.000 | 1 [1–3] | 0.609 | 0/18 |
| GBM ³ | 1.086 | 2 [1–6] | 0.255 | 10/18 |
| MIN | 1.135 | 3 [1–5] | 0.127 | 8/18 |
| ADD | 1.389 | 5 [2–11] | 0.004 | 3/18 |
| LIN5x ³ | 1.564 | 7 [4–8] | 0.000 | 6/18 |
| EMB_Geneformer ³ | 1.792 | 8 [7–10] | 0.000 | 4/18 |
| EMB_scGPT ³ | 1.840 | 9 [7–10] | 0.000 | 4/18 |
| EMB_GenePT ³ | 1.935 | 10 [8–12] | 0.000 | 2/18 |
| GRAPH ³ | 1.965 | 11 [9–12] | 0.000 | 2/18 |
| MLP ³ | 2.080 | 12 [6–12] | 0.000 | 2/18 |

##### k = 10

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| NET_ATT ³ | 0.549 | 1 [1–3] | 0.842 | 17/18 |
| NET_MLP ³ | 0.586 | 2 [2–6] | 0.004 | 16/18 |
| FS_LIN5x ³ | 0.660 | 4 [3–6] | 0.002 | 13/18 |
| FS_LIN5_lam | 0.661 | 5 [2–7] | 0.007 | 12/18 |
| FS_GBM ³ | 0.670 | 6 [3–6] | 0.000 | 13/18 |
| FS_EMB_Geneformer ³ | 0.710 | 7 [6–8] | 0.000 | 12/18 |
| FS_GRAPH ³ | 0.715 | 8 [7–11] | 0.000 | 12/18 |
| FS_EMB_GenePT ³ | 0.722 | 9 [7–11] | 0.000 | 12/18 |
| FS_EMB_scGPT ³ | 0.727 | 10 [7–11] | 0.000 | 12/18 |
| FS_MLP ³ | 0.752 | 11 [7–12] | 0.000 | 13/18 |
| MID | 1.000 | 12 [11–14] | 0.000 | 0/18 |
| MIN | 1.135 | 13 [12–15] | 0.000 | 8/18 |
| ADD | 1.388 | 15 [13–16] | 0.000 | 3/18 |

##### k = 20

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| NET_ATT ³ | 0.472 | 1 [1–4] | 0.804 | 18/18 |
| NET_MLP ³ | 0.505 | 3 [2–7] | 0.002 | 17/18 |
| FS_LIN5_lam | 0.507 | 4 [1–6] | 0.075 | 16/18 |
| FS_LIN5x ³ | 0.513 | 5 [2–6] | 0.000 | 16/18 |
| FS_GBM ³ | 0.523 | 6 [2–6] | 0.000 | 16/18 |
| FS_EMB_Geneformer ³ | 0.562 | 7 [7–9] | 0.000 | 15/18 |
| FS_GRAPH ³ | 0.564 | 8 [6–9] | 0.000 | 15/18 |
| FS_EMB_scGPT ³ | 0.569 | 9 [7–9] | 0.000 | 15/18 |
| FS_EMB_GenePT ³ | 0.590 | 10 [10–11] | 0.000 | 13/18 |
| FS_MLP ³ | 0.605 | 11 [10–11] | 0.000 | 12/18 |
| MID | 1.000 | 12 [12–13] | 0.000 | 0/18 |
| MIN | 1.135 | 13 [12–15] | 0.000 | 8/18 |
| ADD | 1.388 | 15 [13–16] | 0.000 | 3/18 |

##### k = 50

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| NET_ATT ³ | 0.410 | 1 [1–10] | 0.717 | 18/18 |
| FS_LIN5_lam | 0.427 | 2 [1–5] | 0.168 | 18/18 |
| FS_GBM ³ | 0.431 | 4 [2–11] | 0.006 | 18/18 |
| FS_MLP ³ | 0.433 | 5 [2–9] | 0.023 | 18/18 |
| FS_LIN5x ³ | 0.433 | 5 [3–8] | 0.002 | 17/18 |
| FS_GRAPH ³ | 0.435 | 7 [2–10] | 0.008 | 17/18 |
| FS_EMB_GenePT ³ | 0.436 | 8 [3–11] | 0.001 | 17/18 |
| NET_MLP ³ | 0.438 | 9 [2–11] | 0.001 | 18/18 |
| FS_EMB_Geneformer ³ | 0.438 | 9 [6–11] | 0.000 | 17/18 |
| FS_EMB_scGPT ³ | 0.438 | 9 [4–11] | 0.000 | 17/18 |
| MID | 1.000 | 12 [12–14] | 0.000 | 0/18 |
| MIN | 1.134 | 13 [12–15] | 0.000 | 8/18 |
| ADD | 1.389 | 15 [13–16] | 0.000 | 3/18 |

#### Locked test: 4 labs, 31 cell lines, 20 draws

These labs were never used to choose or tune any few-shot method. They were used in earlier zero-shot pilots, so the test is unused for this task but not pristine.

##### k = 0

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| MID | 1.000 | 1 [1–4] | 0.373 | 0/31 |
| GBM ³ | 1.083 | 2 [1–3] | 0.077 | 15/31 |
| MIN | 1.172 | 3 [1–6] | 0.275 | 24/31 |
| ADD | 1.265 | 4 [1–12] | 0.262 | 1/31 |
| LIN5x ³ | 1.604 | 6 [4–9] | 0.000 | 11/31 |
| GRAPH ³ | 1.811 | 8 [5–9] | 0.000 | 11/31 |
| EMB_Geneformer ³ | 1.889 | 9 [6–11] | 0.000 | 8/31 |
| EMB_scGPT ³ | 1.951 | 10 [8–11] | 0.000 | 4/31 |
| EMB_GenePT ³ | 1.993 | 11 [6–12] | 0.000 | 11/31 |
| MLP ³ | 2.121 | 12 [4–12] | 0.000 | 3/31 |

##### k = 10

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| NET_ATT ³ | 0.515 | 2 [1–3] | 0.236 | 30/31 |
| NET_MLP ³ | 0.517 | 3 [1–3] | 0.082 | 30/31 |
| FS_LIN5x ³ | 0.670 | 4 [4–6] | 0.000 | 22/31 |
| FS_LIN5_lam | 0.674 | 5 [4–9] | 0.000 | 24/31 |
| FS_GBM ³ | 0.720 | 6 [6–10] | 0.000 | 20/31 |
| FS_GRAPH ³ | 0.745 | 7 [6–9] | 0.000 | 18/31 |
| FS_EMB_scGPT ³ | 0.758 | 8 [4–12] | 0.000 | 18/31 |
| FS_EMB_GenePT ³ | 0.767 | 9 [7–11] | 0.000 | 18/31 |
| FS_EMB_Geneformer ³ | 0.769 | 10 [8–12] | 0.000 | 18/31 |
| FS_MLP ³ | 0.836 | 11 [11–13] | 0.000 | 17/31 |
| MID | 1.000 | 12 [6–13] | 0.000 | 0/31 |
| MIN | 1.172 | 13 [12–16] | 0.000 | 24/31 |
| ADD | 1.265 | 14 [2–16] | 0.004 | 1/31 |

##### k = 20

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| NET_MLP ³ | 0.424 | 1 [1–3] | 0.343 | 30/31 |
| NET_ATT ³ | 0.425 | 2 [1–4] | 0.386 | 30/31 |
| FS_LIN5x ³ | 0.456 | 4 [3–4] | 0.000 | 28/31 |
| FS_LIN5_lam | 0.460 | 5 [4–5] | 0.000 | 28/31 |
| FS_GBM ³ | 0.499 | 6 [6–8] | 0.000 | 28/31 |
| FS_GRAPH ³ | 0.504 | 7 [6–8] | 0.000 | 29/31 |
| FS_EMB_Geneformer ³ | 0.511 | 8 [7–10] | 0.000 | 28/31 |
| FS_EMB_GenePT ³ | 0.513 | 9 [8–10] | 0.000 | 28/31 |
| FS_EMB_scGPT ³ | 0.514 | 10 [8–11] | 0.000 | 28/31 |
| FS_MLP ³ | 0.529 | 11 [10–12] | 0.000 | 28/31 |
| MID | 1.000 | 12 [12–13] | 0.000 | 0/31 |
| MIN | 1.172 | 13 [12–16] | 0.000 | 24/31 |
| ADD | 1.265 | 14 [6–16] | 0.004 | 1/31 |

##### k = 50

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| NET_MLP ³ | 0.381 | 1 [1–3] | 0.370 | 31/31 |
| NET_ATT ³ | 0.381 | 1 [1–4] | 0.360 | 31/31 |
| FS_LIN5_lam | 0.393 | 4 [3–5] | 0.000 | 31/31 |
| FS_LIN5x ³ | 0.410 | 5 [3–5] | 0.000 | 29/31 |
| FS_GRAPH ³ | 0.416 | 6 [4–11] | 0.000 | 28/31 |
| FS_EMB_scGPT ³ | 0.417 | 7 [6–9] | 0.000 | 28/31 |
| FS_EMB_GenePT ³ | 0.418 | 8 [6–9] | 0.000 | 28/31 |
| FS_EMB_Geneformer ³ | 0.419 | 9 [7–10] | 0.000 | 28/31 |
| FS_GBM ³ | 0.419 | 9 [6–11] | 0.000 | 28/31 |
| FS_MLP ³ | 0.420 | 11 [9–11] | 0.000 | 29/31 |
| MID | 1.000 | 12 [12–13] | 0.000 | 0/31 |
| MIN | 1.172 | 13 [12–16] | 0.000 | 24/31 |
| ADD | 1.265 | 14 [12–16] | 0.001 | 1/31 |

#### Retrospective SHEN26, 2 cell lines, 50 draws

This 2026 screen was never used during development and is not one of the 22 labs.

##### k = 0

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| MID | 1.000 | 1 [1–1] | 1.000 | 0/2 |
| ADD | 1.028 | 2 [2–2] | 0.000 | 0/2 |
| MIN | 1.177 | 4 [4–4] | 0.000 | 0/2 |

##### k = 5

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| MID | 1.000 | 1 [1–2] | 0.745 | 0/2 |
| ADD | 1.028 | 2 [2–3] | 0.000 | 0/2 |
| MIN | 1.177 | 5 [5–6] | 0.000 | 0/2 |
| FS_LIN5_lam | 1.350 | 7 [5–7] | 0.000 | 0/2 |

##### k = 20

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| MID | 1.000 | 2 [2–3] | 0.000 | 0/2 |
| ADD | 1.029 | 3 [3–4] | 0.000 | 0/2 |
| FS_LIN5_lam | 1.046 | 4 [2–5] | 0.000 | 1/2 |
| MIN | 1.177 | 6 [6–6] | 0.000 | 0/2 |

### Zero-shot and auxiliary tasks (22 labs)

#### Task a: held-out lab (LOLO), zero-shot pair-score MSE
22 labs, 411,098 pairs. Ratios < 1 favour the method. CI = lab bootstrap.

| method | geo-mean MSE | vs MID (best fixed rule): ratio [95% CI] wins | vs MIN: ratio [95% CI] wins |
|---|---|---|---|
| MID | 0.0727 | 1.000 [1.000, 1.000] 0/22 | 0.863 [0.652, 1.132] 12/22 |
| BEST_RULE | 0.0727 | 1.000 [1.000, 1.000] 0/22 | 0.863 [0.652, 1.132] 12/22 |
| MIN | 0.0843 | 1.159 [0.883, 1.533] 10/22 | 1.000 [1.000, 1.000] 0/22 |
| ATLAS | 0.0936 | 1.286 [1.097, 1.572] 5/22 | 1.110 [0.835, 1.474] 12/22 |
| ADD | 0.0990 | 1.361 [1.086, 1.729] 4/22 | 1.174 [0.727, 1.897] 7/22 |
| LIN5 | 0.1175 | 1.616 [1.195, 2.262] 7/22 | 1.394 [1.008, 1.953] 11/22 |

#### Task a_fs20: held-out lab, few-shot track (20 calibration pairs per lab; scored on the rest)

| method | geo-mean MSE | vs FS_BEST_RULE: ratio [95% CI] wins | vs MID (best fixed rule): ratio [95% CI] wins |
|---|---|---|---|
| FS_LIN5 | 0.0432 | 0.758 [0.596, 0.953] 15/22 | 0.594 [0.436, 0.801] 18/22 |
| FS_BEST_RULE | 0.0570 | 1.000 [1.000, 1.000] 0/22 | 0.784 [0.665, 0.910] 11/22 |
| MID | 0.0728 | 1.276 [1.099, 1.504] 4/22 | 1.000 [1.000, 1.000] 0/22 |
| BEST_RULE | 0.0728 | 1.276 [1.099, 1.504] 4/22 | 1.000 [1.000, 1.000] 0/22 |
| MIN | 0.0844 | 1.480 [1.140, 2.004] 2/22 | 1.160 [0.884, 1.533] 10/22 |
| ATLAS | 0.0935 | 1.640 [1.339, 2.063] 5/22 | 1.285 [1.093, 1.575] 5/22 |
| ADD | 0.0990 | 1.736 [1.349, 2.361] 1/22 | 1.360 [1.086, 1.727] 4/22 |
| LIN5 | 0.1176 | 2.063 [1.400, 3.138] 5/22 | 1.616 [1.195, 2.262] 7/22 |

#### Task b: held-out genes within lab (both genes unseen in-lab), MSE
18 labs with >= 1,000 pairs, 81,885 test pairs.

| method | geo-mean MSE | vs LIN5: ratio [95% CI] wins | vs MID (best fixed rule): ratio [95% CI] wins |
|---|---|---|---|
| LIN5 | 0.0306 | 1.000 [1.000, 1.000] 0/18 | 0.383 [0.286, 0.511] 18/18 |
| BEST_RULE | 0.0585 | 1.914 [1.553, 2.407] 0/18 | 0.733 [0.608, 0.870] 10/18 |
| MID | 0.0798 | 2.611 [1.957, 3.501] 0/18 | 1.000 [1.000, 1.000] 0/18 |
| MIN | 0.0946 | 3.096 [2.277, 4.382] 0/18 | 1.185 [0.867, 1.662] 8/18 |
| ATLAS | 0.1002 | 3.281 [2.401, 4.475] 0/18 | 1.256 [1.091, 1.516] 3/18 |
| ADD | 0.1061 | 3.474 [2.292, 5.578] 0/18 | 1.330 [1.000, 1.786] 4/18 |

#### Task c: strong negative interaction (robust z of gA <= -2), per-lab AUROC

| method | median AUROC [95% CI] | wins vs rule | median ΔAUROC vs rule |
|---|---|---|---|
| ATLAS | 0.795 [0.675, 0.852] | 13/22 | +0.000 |
| BEST_RULE | 0.709 [0.583, 0.814] | 10/22 | +0.000 |
| RULE_ADD_MINUS_MIN | 0.708 [0.583, 0.814] | 0/22 | +0.000 |
| LIN5 | 0.621 [0.521, 0.747] | 4/22 | -0.055 |

#### Task d: cross-lab reproducibility (descriptive)
93 lab pairs with >= 20 shared pairs. Median between-lab Spearman rho of gA = 0.211 (lab-bootstrap 95% CI 0.128 to 0.280). rho vs log(overlap): -0.052.

| lab | median rho with other labs |
|---|---|
| HARLE25 | 0.509 |
| NAJM18 | 0.327 |
| TANG22 | 0.280 |
| DEDE20 | 0.279 |
| IN4MER24 | 0.274 |
| THOMPSON21 | 0.264 |
| BURGOLD25 | 0.263 |
| KLINGBEIL24 | 0.239 |
| DU17 | 0.235 |
| PARRISH21 | 0.226 |
| SPIDR25 | 0.215 |
| CHYMERA20 | 0.196 |
| ITO21 | 0.174 |
| HORLBECK18 | 0.162 |
| WONG16 | 0.138 |
| SCHEMATIC25 | 0.119 |
| ABBVIE25 | 0.110 |
| HAN17 | 0.077 |
| SHEN17 | 0.077 |
| ZHAO18 | 0.058 |
| SLC25 | -0.017 |
| DIEHL21 | -0.240 |

### Shipped data only: 17 labs, reproduced by `pytest`

These are the numbers anyone can regenerate from this repo alone. dev here is the 16 shipped dev labs, and test is BURGOLD25, the only shipped test lab.

#### dev: 16 labs, 16 units

##### k = 0

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| MID | 1.000 | 1 [1–2] | 0.850 | 0/16 |
| MIN | 1.199 | 2 [1–3] | 0.139 | 7/16 |
| ADD | 1.357 | 3 [2–3] | 0.011 | 3/16 |

##### k = 10

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| FS_LIN5_lam | 0.660 | 1 [1–1] | 0.993 | 10/16 |
| MID | 1.000 | 2 [2–3] | 0.005 | 0/16 |
| MIN | 1.200 | 3 [2–4] | 0.000 | 7/16 |
| ADD | 1.357 | 4 [3–4] | 0.003 | 3/16 |

##### k = 20

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| FS_LIN5_lam | 0.492 | 1 [1–1] | 1.000 | 14/16 |
| MID | 1.000 | 2 [2–3] | 0.000 | 0/16 |
| MIN | 1.199 | 3 [2–4] | 0.000 | 7/16 |
| ADD | 1.357 | 4 [3–4] | 0.000 | 3/16 |

##### k = 50

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| FS_LIN5_lam | 0.416 | 1 [1–1] | 1.000 | 16/16 |
| MID | 1.000 | 2 [2–3] | 0.000 | 0/16 |
| MIN | 1.198 | 3 [2–4] | 0.000 | 7/16 |
| ADD | 1.357 | 4 [3–4] | 0.000 | 3/16 |

#### test: 1 labs, 1 units

##### k = 0

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| MIN | 0.633 | 1 [1–1] | 1.000 | 1/1 |
| MID | 1.000 | 2 [2–2] | 0.000 | 0/1 |
| ADD | 1.745 | 3 [3–3] | 0.000 | 0/1 |

##### k = 10

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| FS_LIN5_lam | 0.278 | 1 [1–1] | 1.000 | 1/1 |
| MIN | 0.633 | 2 [2–2] | 0.000 | 1/1 |
| MID | 1.000 | 3 [3–3] | 0.000 | 0/1 |
| ADD | 1.745 | 4 [4–4] | 0.000 | 0/1 |

##### k = 20

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| FS_LIN5_lam | 0.142 | 1 [1–1] | 1.000 | 1/1 |
| MIN | 0.633 | 2 [2–2] | 0.000 | 1/1 |
| MID | 1.000 | 3 [3–3] | 0.000 | 0/1 |
| ADD | 1.745 | 4 [4–4] | 0.000 | 0/1 |

##### k = 50

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| FS_LIN5_lam | 0.122 | 1 [1–1] | 1.000 | 1/1 |
| MIN | 0.633 | 2 [2–2] | 0.000 | 1/1 |
| MID | 1.000 | 3 [3–3] | 0.000 | 0/1 |
| ADD | 1.745 | 4 [4–4] | 0.000 | 0/1 |

#### Retrospective SHEN26: 1 lab, 2 units

##### k = 0

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| MID | 1.000 | 1 [1–1] | 1.000 | 0/2 |
| ADD | 1.028 | 2 [2–2] | 0.000 | 0/2 |
| MIN | 1.177 | 3 [3–3] | 0.000 | 0/2 |

##### k = 5

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| MID | 1.000 | 1 [1–1] | 1.000 | 0/2 |
| ADD | 1.028 | 2 [2–2] | 0.000 | 0/2 |
| MIN | 1.177 | 3 [3–4] | 0.000 | 0/2 |
| FS_LIN5_lam | 1.350 | 4 [3–4] | 0.000 | 0/2 |

##### k = 20

| method | ratio vs MID | rank [95% CI] | P(rank 1) | units better than MID |
|---|---|---|---|---|
| MID | 1.000 | 1 [1–2] | 0.773 | 0/2 |
| ADD | 1.029 | 2 [2–3] | 0.000 | 0/2 |
| FS_LIN5_lam | 1.046 | 3 [1–3] | 0.227 | 1/2 |
| MIN | 1.177 | 4 [4–4] | 0.000 | 0/2 |

#### Tasks a–d on the 17 shipped labs

##### Task a: held-out lab (LOLO), zero-shot pair-score MSE
17 labs, 334,669 pairs. Ratios < 1 favour the method. CI = lab bootstrap.

| method | geo-mean MSE | vs MID (best fixed rule): ratio [95% CI] wins | vs MIN: ratio [95% CI] wins |
|---|---|---|---|
| MID | 0.0832 | 1.000 [1.000, 1.000] 0/17 | 0.866 [0.631, 1.178] 9/17 |
| BEST_RULE | 0.0832 | 1.000 [1.000, 1.000] 0/17 | 0.866 [0.631, 1.178] 9/17 |
| ATLAS | 0.0937 | 1.126 [0.891, 1.490] 9/17 | 0.975 [0.675, 1.429] 9/17 |
| MIN | 0.0961 | 1.155 [0.849, 1.584] 8/17 | 1.000 [1.000, 1.000] 0/17 |
| ADD | 0.1145 | 1.377 [1.087, 1.758] 3/17 | 1.192 [0.713, 2.040] 5/17 |
| LIN5 | 0.1527 | 1.836 [1.242, 2.892] 7/17 | 1.589 [1.076, 2.434] 8/17 |

##### Task a_fs20: held-out lab, few-shot track (20 calibration pairs per lab; scored on the rest)

| method | geo-mean MSE | vs FS_BEST_RULE: ratio [95% CI] wins | vs MID (best fixed rule): ratio [95% CI] wins |
|---|---|---|---|
| FS_LIN5 | 0.0475 | 0.704 [0.531, 0.933] 13/17 | 0.571 [0.390, 0.839] 14/17 |
| FS_BEST_RULE | 0.0675 | 1.000 [1.000, 1.000] 0/17 | 0.811 [0.682, 0.953] 8/17 |
| MID | 0.0832 | 1.234 [1.050, 1.465] 4/17 | 1.000 [1.000, 1.000] 0/17 |
| BEST_RULE | 0.0832 | 1.234 [1.050, 1.465] 4/17 | 1.000 [1.000, 1.000] 0/17 |
| ATLAS | 0.0939 | 1.392 [1.046, 1.885] 8/17 | 1.128 [0.891, 1.497] 9/17 |
| MIN | 0.0962 | 1.426 [1.076, 1.970] 2/17 | 1.156 [0.848, 1.585] 8/17 |
| ADD | 0.1145 | 1.697 [1.261, 2.392] 1/17 | 1.376 [1.086, 1.757] 3/17 |
| LIN5 | 0.1528 | 2.265 [1.411, 3.874] 4/17 | 1.836 [1.242, 2.893] 6/17 |

##### Task b: held-out genes within lab (both genes unseen in-lab), MSE
13 labs with >= 1,000 pairs, 66,676 test pairs.

| method | geo-mean MSE | vs LIN5: ratio [95% CI] wins | vs MID (best fixed rule): ratio [95% CI] wins |
|---|---|---|---|
| LIN5 | 0.0363 | 1.000 [1.000, 1.000] 0/13 | 0.366 [0.244, 0.521] 13/13 |
| BEST_RULE | 0.0738 | 2.032 [1.594, 2.683] 0/13 | 0.743 [0.596, 0.904] 7/13 |
| MID | 0.0993 | 2.736 [1.920, 4.093] 0/13 | 1.000 [1.000, 1.000] 0/13 |
| ATLAS | 0.1094 | 3.012 [2.064, 4.435] 1/13 | 1.101 [0.927, 1.409] 6/13 |
| MIN | 0.1181 | 3.254 [2.227, 5.093] 0/13 | 1.189 [0.796, 1.789] 6/13 |
| ADD | 0.1329 | 3.661 [2.153, 6.693] 0/13 | 1.338 [0.962, 1.884] 3/13 |

##### Task c: strong negative interaction (robust z of gA <= -2), per-lab AUROC

| method | median AUROC [95% CI] | wins vs rule | median ΔAUROC vs rule |
|---|---|---|---|
| ATLAS | 0.808 [0.746, 0.884] | 12/17 | +0.004 |
| BEST_RULE | 0.723 [0.573, 0.823] | 9/17 | +0.000 |
| RULE_ADD_MINUS_MIN | 0.722 [0.573, 0.823] | 0/17 | +0.000 |
| LIN5 | 0.665 [0.530, 0.799] | 4/17 | -0.043 |

##### Task d: cross-lab reproducibility (descriptive)
46 lab pairs with >= 20 shared pairs. Median between-lab Spearman rho of gA = 0.261 (lab-bootstrap 95% CI 0.198 to 0.350). rho vs log(overlap): +0.025.

| lab | median rho with other labs |
|---|---|
| HARLE25 | 0.509 |
| NAJM18 | 0.421 |
| DEDE20 | 0.322 |
| BURGOLD25 | 0.313 |
| PARRISH21 | 0.293 |
| IN4MER24 | 0.280 |
| THOMPSON21 | 0.267 |
| TANG22 | 0.263 |
| SHEN17 | 0.258 |
| SPIDR25 | 0.221 |
| CHYMERA20 | 0.218 |
| ITO21 | 0.197 |
| WONG16 | 0.174 |
| HORLBECK18 | 0.158 |
| SLC25 | -0.090 |
| DIEHL21 | -0.300 |

### Shipped few-shot comparison

Nine embedding baselines use the same ridge head on distinct, pinned banks. The shipped comparison also includes the official K562 API run, `Opal-v1-API-K562`. The [few-shot comparison](shipped-fewshot.json) gives ratios against MID for each method and ships alongside the original full-data leaderboard. The [adapter documentation](../README.md#foundation-model-adapters) records the checkpoint representations and how to reproduce the comparison.

#### At k = 20

| Method | Development | Locked test | Fresh SHEN26 |
|---|---:|---:|---:|
| FS_LIN5_lam | 0.492 | 0.142 | 1.046 |
| Opal-v1-API-K562 | 1.008 | 1.004 | 1.000 |
| GenePT-ridge | 1.479 | 0.399 | 2.190 |
| ESM2-ridge | 1.375 | 0.324 | 2.086 |
| Geneformer-v2-ridge | 1.452 | 0.383 | 2.065 |
| scGPT-human-ridge | 1.475 | 0.389 | 1.911 |
| scGPT-pancancer-ridge | 1.437 | 0.384 | 1.909 |
| GeneCompass-ridge | 1.529 | 0.472 | 1.956 |
| UCE-33L-ridge | 1.384 | 0.361 | 1.959 |
| scFoundation-ridge | 1.409 | 0.373 | 1.918 |
| scPRINT-ridge | 1.434 | 0.369 | 1.957 |

### Supplemental tracks

These tables cover every shipped split and calibration budget. They retain the historical model roster at each budget. A method with only published aggregate error rows is listed below the relevant supplemental table because its pair predictions can't be reconstructed from MSE.

Unseen-gene scores use the allowed training roster and the current draw's calibration roster. The official K562 API entry also counts genes with positive training degree in the checkpoint schema as seen. HORLBECK18 supplied its checkpoint training labels, so that screen is excluded from its unseen-gene scores. The point scorer uses target MID on that screen and for API abstentions.

MSE and mean interval width are in normalized growth units squared and normalized growth units, respectively. Precision, recall and interval coverage are fractions. Target-screen intervals use held-out calibration residuals. A dagger marks an interval whose radius came from an allowed training screen because the target budget was too small. The two interval sources have different assumptions about transfer, so compare coverage and width with the source in view. Point scores use the original predictors. The [track definitions](../README.md#supplemental-tracks) give the split and aggregation rules. The [unrounded scores](track-scores.json) include unseen-gene pair counts summed over draws.

Reproduce the tables with `opal-bench-score tracks --data data/redistributable --opal-v1 DIR --baseline-intervals --training-intervals --historical-rows leaderboard/rows.csv.gz`. Add `--embedding-heads` with the banks described in the [README](../README.md#foundation-model-adapters) to reproduce their rows.

#### Shipped development

##### Measured pairs, k = 0

| method | MSE | unseen MSE | one unseen MSE | both unseen MSE | synergy precision | synergy recall | buffering precision | buffering recall | 90% coverage | mean interval width |
|---|---|---|---|---|---|---|---|---|---|---|
| ADD | 0.5755 | 0.7663 | 0.6775 | 1.0600 | 0.0628 | 0.0628 | 0.0508 | 0.0508 | 0.7359 † | 0.7963 † |
| ESM2-ridge | 4.6985 | 7.2173 | 6.2182 | 10.5745 | 0.1718 | 0.1718 | 0.3234 | 0.3234 | 0.6677 † | 0.6438 † |
| GeneCompass-ridge | 5.5579 | 8.5944 | 7.2132 | 13.2464 | 0.1677 | 0.1677 | 0.3304 | 0.3304 | 0.6474 † | 0.6227 † |
| GenePT-ridge | 5.4918 | 8.4774 | 7.1176 | 13.0647 | 0.1661 | 0.1661 | 0.2928 | 0.2928 | 0.6680 † | 0.6641 † |
| Geneformer-v2-ridge | 5.6303 | 8.7068 | 7.3027 | 13.4367 | 0.1729 | 0.1729 | 0.3339 | 0.3339 | 0.6386 † | 0.6146 † |
| MID | 1.2328 | 1.8211 | 1.6950 | 2.2388 | 0.2218 | 0.2218 | 0.4590 | 0.4590 | 0.7134 † | 0.5602 † |
| MIN | 5.2086 | 7.9727 | 7.2658 | 10.3508 | 0.2213 | 0.2213 | 0.4550 | 0.4550 | 0.6214 † | 0.4062 † |
| Opal-v1-API-K562 | 1.2365 | 1.9485 | 1.8133 | 2.3961 | 0.2207 | 0.2207 | 0.4596 | 0.4596 | 0.6869 † | 0.5284 † |
| UCE-33L-ridge | 5.7121 | 8.8399 | 7.3909 | 13.7208 | 0.2028 | 0.2028 | 0.3283 | 0.3283 | 0.6393 † | 0.6202 † |
| scFoundation-ridge | 5.5067 | 8.5108 | 7.1624 | 13.0534 | 0.1972 | 0.1972 | 0.3266 | 0.3266 | 0.6431 † | 0.6132 † |
| scGPT-human-ridge | 5.2957 | 8.1735 | 6.9264 | 12.3765 | 0.1713 | 0.1713 | 0.3187 | 0.3187 | 0.6443 † | 0.6227 † |
| scGPT-pancancer-ridge | 5.8010 | 8.9802 | 7.4924 | 13.9938 | 0.1678 | 0.1678 | 0.3246 | 0.3246 | 0.6495 † | 0.6313 † |
| scPRINT-ridge | 5.1250 | 7.8978 | 6.7323 | 11.8245 | 0.1541 | 0.1541 | 0.3319 | 0.3319 | 0.6446 † | 0.6203 † |

Historical few-shot scores only for `EMB_GenePT`, `EMB_Geneformer`, `EMB_scGPT`, `GBM`, `GRAPH`, `LIN5x`, `MLP`.

##### Measured pairs, k = 10

| method | MSE | unseen MSE | one unseen MSE | both unseen MSE | synergy precision | synergy recall | buffering precision | buffering recall | 90% coverage | mean interval width |
|---|---|---|---|---|---|---|---|---|---|---|
| ADD | 0.5754 | 0.7632 | 0.7049 | 1.0046 | 0.0626 | 0.0626 | 0.0510 | 0.0510 | 0.9031 | 1.9548 |
| ESM2-ridge | 1.4459 | 2.2682 | 1.6842 | 4.6733 | 0.1343 | 0.1343 | 0.2687 | 0.2687 | 0.6672 † | 0.5274 † |
| FS_LIN5_lam | 3.6461 | 6.3226 | 3.9151 | 16.3493 | 0.2299 | 0.2299 | 0.4405 | 0.4405 | 0.6567 † | 0.3574 † |
| GeneCompass-ridge | 1.2573 | 1.8957 | 1.4702 | 3.6495 | 0.1278 | 0.1278 | 0.2680 | 0.2680 | 0.6748 † | 0.5460 † |
| GenePT-ridge | 0.9347 | 1.3663 | 1.1080 | 2.4547 | 0.1209 | 0.1209 | 0.2610 | 0.2610 | 0.6682 † | 0.5428 † |
| Geneformer-v2-ridge | 0.8478 | 1.2318 | 0.9932 | 2.2330 | 0.1167 | 0.1167 | 0.2786 | 0.2786 | 0.6751 † | 0.5382 † |
| MID | 1.2330 | 1.7980 | 1.6770 | 2.3070 | 0.2224 | 0.2224 | 0.4567 | 0.4567 | 0.9026 | 2.0842 |
| MIN | 5.2088 | 7.8763 | 7.2720 | 10.4517 | 0.2223 | 0.2223 | 0.4534 | 0.4534 | 0.9047 | 3.4519 |
| Opal-v1-API-K562 | 1.2366 | 1.9237 | 1.7940 | 2.4692 | 0.2218 | 0.2218 | 0.4568 | 0.4568 | 0.9030 | 2.0907 |
| UCE-33L-ridge | 1.7438 | 2.7292 | 2.0627 | 5.5424 | 0.1269 | 0.1269 | 0.2666 | 0.2666 | 0.6704 † | 0.5452 † |
| scFoundation-ridge | 1.2247 | 1.8592 | 1.4382 | 3.5874 | 0.1393 | 0.1393 | 0.2752 | 0.2752 | 0.6778 † | 0.5306 † |
| scGPT-human-ridge | 0.7005 | 0.9893 | 0.8480 | 1.5908 | 0.1264 | 0.1264 | 0.2775 | 0.2775 | 0.6918 † | 0.5529 † |
| scGPT-pancancer-ridge | 1.0674 | 1.6400 | 1.2195 | 3.3805 | 0.1318 | 0.1318 | 0.2768 | 0.2768 | 0.6808 † | 0.5439 † |
| scPRINT-ridge | 0.9959 | 1.4829 | 1.1705 | 2.7905 | 0.1168 | 0.1168 | 0.2763 | 0.2763 | 0.6598 † | 0.5243 † |

Historical few-shot scores only for `FS_EMB_GenePT`, `FS_EMB_Geneformer`, `FS_EMB_scGPT`, `FS_GBM`, `FS_GRAPH`, `FS_LIN5x`, `FS_MLP`, `NET_ATT`, `NET_MLP`.

##### Measured pairs, k = 20

| method | MSE | unseen MSE | one unseen MSE | both unseen MSE | synergy precision | synergy recall | buffering precision | buffering recall | 90% coverage | mean interval width |
|---|---|---|---|---|---|---|---|---|---|---|
| ADD | 0.5755 | 0.7599 | 0.7127 | 0.9903 | 0.0627 | 0.0627 | 0.0505 | 0.0505 | 0.9062 | 1.6767 |
| ESM2-ridge | 0.7480 | 1.0015 | 0.8937 | 1.4856 | 0.1283 | 0.1283 | 0.2331 | 0.2331 | 0.9049 | 1.7505 |
| FS_LIN5_lam | 0.5542 | 0.8208 | 0.6925 | 1.4213 | 0.2416 | 0.2416 | 0.4431 | 0.4431 | 0.9018 | 1.5474 |
| GeneCompass-ridge | 0.8721 | 1.1556 | 1.0297 | 1.7580 | 0.1204 | 0.1204 | 0.2293 | 0.2293 | 0.9059 | 2.4183 |
| GenePT-ridge | 0.8303 | 1.1327 | 0.9880 | 1.8210 | 0.1122 | 0.1122 | 0.2279 | 0.2279 | 0.9087 | 1.9810 |
| Geneformer-v2-ridge | 0.7459 | 0.9948 | 0.8938 | 1.4854 | 0.1176 | 0.1176 | 0.2257 | 0.2257 | 0.9119 | 1.7894 |
| MID | 1.2329 | 1.8000 | 1.6876 | 2.3619 | 0.2220 | 0.2220 | 0.4569 | 0.4569 | 0.9053 | 1.8924 |
| MIN | 5.2089 | 7.8823 | 7.3446 | 10.5929 | 0.2216 | 0.2216 | 0.4535 | 0.4535 | 0.9087 | 3.0994 |
| Opal-v1-API-K562 | 1.2365 | 1.9259 | 1.8054 | 2.5280 | 0.2208 | 0.2208 | 0.4572 | 0.4572 | 0.9055 | 1.8942 |
| UCE-33L-ridge | 0.8088 | 1.0854 | 0.9693 | 1.6148 | 0.1225 | 0.1225 | 0.2413 | 0.2413 | 0.9081 | 1.9318 |
| scFoundation-ridge | 0.7917 | 1.0685 | 0.9398 | 1.6719 | 0.1249 | 0.1249 | 0.2307 | 0.2307 | 0.9061 | 1.9652 |
| scGPT-human-ridge | 0.9284 | 1.3057 | 1.1111 | 2.2601 | 0.1178 | 0.1178 | 0.2305 | 0.2305 | 0.9114 | 1.7816 |
| scGPT-pancancer-ridge | 0.7740 | 1.0312 | 0.9141 | 1.5860 | 0.1204 | 0.1204 | 0.2266 | 0.2266 | 0.9086 | 1.9581 |
| scPRINT-ridge | 0.7347 | 0.9827 | 0.8810 | 1.4706 | 0.1168 | 0.1168 | 0.2373 | 0.2373 | 0.9105 | 1.6691 |

Historical few-shot scores only for `FS_EMB_GenePT`, `FS_EMB_Geneformer`, `FS_EMB_scGPT`, `FS_GBM`, `FS_GRAPH`, `FS_LIN5x`, `FS_MLP`, `NET_ATT`, `NET_MLP`.

##### Measured pairs, k = 50

| method | MSE | unseen MSE | one unseen MSE | both unseen MSE | synergy precision | synergy recall | buffering precision | buffering recall | 90% coverage | mean interval width |
|---|---|---|---|---|---|---|---|---|---|---|
| ADD | 0.5758 | 0.7243 | 0.7072 | 0.8687 | 0.0623 | 0.0623 | 0.0503 | 0.0503 | 0.9024 | 1.4957 |
| ESM2-ridge | 0.8828 | 1.1121 | 1.0620 | 1.4425 | 0.1439 | 0.1439 | 0.2746 | 0.2746 | 0.9165 | 1.9141 |
| FS_LIN5_lam | 0.3687 | 0.5021 | 0.4755 | 0.7138 | 0.2407 | 0.2407 | 0.4591 | 0.4591 | 0.9218 | 1.4115 |
| GeneCompass-ridge | 0.9257 | 1.1040 | 1.0746 | 1.4114 | 0.1290 | 0.1290 | 0.2585 | 0.2585 | 0.9185 | 2.1185 |
| GenePT-ridge | 0.9267 | 1.1696 | 1.1233 | 1.6095 | 0.1341 | 0.1341 | 0.2815 | 0.2815 | 0.9235 | 2.1794 |
| Geneformer-v2-ridge | 0.9229 | 1.1351 | 1.0963 | 1.4055 | 0.1277 | 0.1277 | 0.2719 | 0.2719 | 0.9208 | 2.0325 |
| MID | 1.2328 | 1.7239 | 1.6470 | 2.3695 | 0.2227 | 0.2227 | 0.4543 | 0.4543 | 0.9035 | 1.8060 |
| MIN | 5.2090 | 7.4450 | 7.1164 | 10.2538 | 0.2227 | 0.2227 | 0.4513 | 0.4513 | 0.9015 | 3.0164 |
| Opal-v1-API-K562 | 1.2364 | 1.8443 | 1.7619 | 2.5362 | 0.2212 | 0.2212 | 0.4543 | 0.4543 | 0.9037 | 1.8078 |
| UCE-33L-ridge | 0.8096 | 1.0401 | 0.9771 | 1.5585 | 0.1374 | 0.1374 | 0.2899 | 0.2899 | 0.9221 | 1.9758 |
| scFoundation-ridge | 0.9542 | 1.2103 | 1.1581 | 1.6604 | 0.1395 | 0.1395 | 0.2749 | 0.2749 | 0.9211 | 1.9849 |
| scGPT-human-ridge | 0.8823 | 1.0141 | 0.9999 | 1.1998 | 0.1377 | 0.1377 | 0.2792 | 0.2792 | 0.9205 | 2.0143 |
| scGPT-pancancer-ridge | 0.9734 | 1.1260 | 1.1117 | 1.2562 | 0.1398 | 0.1398 | 0.2864 | 0.2864 | 0.9206 | 2.0747 |
| scPRINT-ridge | 0.8894 | 1.1229 | 1.0724 | 1.5725 | 0.1384 | 0.1384 | 0.2846 | 0.2846 | 0.9213 | 2.0288 |

Historical few-shot scores only for `FS_EMB_GenePT`, `FS_EMB_Geneformer`, `FS_EMB_scGPT`, `FS_GBM`, `FS_GRAPH`, `FS_LIN5x`, `FS_MLP`, `NET_ATT`, `NET_MLP`.

#### Shipped locked test

##### Measured pairs, k = 0

| method | MSE | unseen MSE | one unseen MSE | both unseen MSE | synergy precision | synergy recall | buffering precision | buffering recall | 90% coverage | mean interval width |
|---|---|---|---|---|---|---|---|---|---|---|
| ADD | 0.9366 | 0.9305 | 0.9251 | 1.1645 | 0.0508 | 0.0508 | 0.0177 | 0.0177 | 0.0468 † | 0.7602 † |
| ESM2-ridge | 1.0512 | 1.0610 | 1.0622 | 1.0095 | 0.1039 | 0.1039 | 0.3908 | 0.3908 | 0.0136 † | 0.6165 † |
| GeneCompass-ridge | 1.1518 | 1.1281 | 1.1297 | 1.0597 | 0.1039 | 0.1039 | 0.4156 | 0.4156 | 0.0085 † | 0.6025 † |
| GenePT-ridge | 1.0280 | 1.0113 | 1.0136 | 0.9114 | 0.1145 | 0.1145 | 0.4026 | 0.4026 | 0.0143 † | 0.6137 † |
| Geneformer-v2-ridge | 1.1243 | 1.1028 | 1.1043 | 1.0366 | 0.0874 | 0.0874 | 0.4026 | 0.4026 | 0.0092 † | 0.5917 † |
| MID | 0.5368 | 0.5280 | 0.5275 | 0.5467 | 0.0531 | 0.0531 | 0.5136 | 0.5136 | 0.0749 † | 0.5565 † |
| MIN | 0.3401 | 0.3317 | 0.3354 | 0.1708 | 0.0519 | 0.0519 | 0.5124 | 0.5124 | 0.2080 † | 0.4059 † |
| Opal-v1-API-K562 | 0.5388 | 0.5280 | 0.5275 | 0.5467 | 0.0543 | 0.0543 | 0.5159 | 0.5159 | 0.0747 † | 0.5519 † |
| UCE-33L-ridge | 1.1574 | 1.1271 | 1.1303 | 0.9838 | 0.0980 | 0.0980 | 0.3943 | 0.3943 | 0.0081 † | 0.5993 † |
| scFoundation-ridge | 1.1552 | 1.1212 | 1.1240 | 0.9984 | 0.0980 | 0.0980 | 0.3896 | 0.3896 | 0.0082 † | 0.5923 † |
| scGPT-human-ridge | 1.1053 | 1.0858 | 1.0881 | 0.9882 | 0.0968 | 0.0968 | 0.3955 | 0.3955 | 0.0096 † | 0.5992 † |
| scGPT-pancancer-ridge | 1.1189 | 1.0888 | 1.0899 | 1.0417 | 0.0945 | 0.0945 | 0.3991 | 0.3991 | 0.0098 † | 0.6050 † |
| scPRINT-ridge | 1.1112 | 1.0923 | 1.0943 | 1.0063 | 0.0968 | 0.0968 | 0.4309 | 0.4309 | 0.0084 † | 0.5828 † |

Historical few-shot scores only for `EMB_GenePT`, `EMB_Geneformer`, `EMB_scGPT`, `GBM`, `GRAPH`, `LIN5x`, `MLP`.

##### Measured pairs, k = 10

| method | MSE | unseen MSE | one unseen MSE | both unseen MSE | synergy precision | synergy recall | buffering precision | buffering recall | 90% coverage | mean interval width |
|---|---|---|---|---|---|---|---|---|---|---|
| ADD | 0.9366 | 0.9268 | 0.9223 | 1.1639 | 0.0508 | 0.0508 | 0.0180 | 0.0180 | 0.9023 | 2.7239 |
| ESM2-ridge | 0.2390 | 0.2608 | 0.2594 | 0.3417 | 0.0717 | 0.0717 | 0.3252 | 0.3252 | 0.4212 † | 0.5268 † |
| FS_LIN5_lam | 0.1962 | 0.1864 | 0.1880 | 0.0577 | 0.0602 | 0.0602 | 0.3133 | 0.3133 | 0.4619 † | 0.3643 † |
| GeneCompass-ridge | 0.3163 | 0.3257 | 0.3230 | 0.4770 | 0.0672 | 0.0672 | 0.3194 | 0.3194 | 0.3642 † | 0.5379 † |
| GenePT-ridge | 0.2877 | 0.2919 | 0.2930 | 0.2273 | 0.0979 | 0.0979 | 0.2859 | 0.2859 | 0.3906 † | 0.5413 † |
| Geneformer-v2-ridge | 0.3466 | 0.3385 | 0.3388 | 0.3307 | 0.0677 | 0.0677 | 0.3434 | 0.3434 | 0.3344 † | 0.5348 † |
| MID | 0.5368 | 0.5276 | 0.5273 | 0.5463 | 0.0531 | 0.0531 | 0.5132 | 0.5132 | 0.9250 | 2.3923 |
| MIN | 0.3400 | 0.3342 | 0.3373 | 0.1706 | 0.0519 | 0.0519 | 0.5126 | 0.5126 | 0.9421 | 2.2752 |
| Opal-v1-API-K562 | 0.5388 | 0.5276 | 0.5273 | 0.5463 | 0.0543 | 0.0543 | 0.5162 | 0.5162 | 0.9241 | 2.3923 |
| UCE-33L-ridge | 0.2942 | 0.2731 | 0.2740 | 0.2132 | 0.0556 | 0.0556 | 0.3190 | 0.3190 | 0.3943 † | 0.5469 † |
| scFoundation-ridge | 0.3127 | 0.3010 | 0.3024 | 0.2317 | 0.0633 | 0.0633 | 0.3452 | 0.3452 | 0.3636 † | 0.5326 † |
| scGPT-human-ridge | 0.3135 | 0.3292 | 0.3246 | 0.5745 | 0.0757 | 0.0757 | 0.3468 | 0.3468 | 0.3774 † | 0.5528 † |
| scGPT-pancancer-ridge | 0.3480 | 0.3557 | 0.3541 | 0.4284 | 0.0724 | 0.0724 | 0.3335 | 0.3335 | 0.3394 † | 0.5354 † |
| scPRINT-ridge | 0.2821 | 0.2942 | 0.2900 | 0.5144 | 0.0653 | 0.0653 | 0.3554 | 0.3554 | 0.3930 † | 0.5141 † |

Historical few-shot scores only for `FS_EMB_GenePT`, `FS_EMB_Geneformer`, `FS_EMB_scGPT`, `FS_GBM`, `FS_GRAPH`, `FS_LIN5x`, `FS_MLP`, `NET_ATT`, `NET_MLP`.

##### Measured pairs, k = 20

| method | MSE | unseen MSE | one unseen MSE | both unseen MSE | synergy precision | synergy recall | buffering precision | buffering recall | 90% coverage | mean interval width |
|---|---|---|---|---|---|---|---|---|---|---|
| ADD | 0.9366 | 0.9217 | 0.9182 | 1.1682 | 0.0508 | 0.0508 | 0.0181 | 0.0181 | 0.9086 | 2.5491 |
| ESM2-ridge | 0.1818 | 0.1950 | 0.1943 | 0.2655 | 0.0572 | 0.0572 | 0.3675 | 0.3675 | 0.9208 | 1.8431 |
| FS_LIN5_lam | 0.0780 | 0.0739 | 0.0744 | 0.0428 | 0.0780 | 0.0780 | 0.5525 | 0.5525 | 0.9147 | 1.2579 |
| GeneCompass-ridge | 0.2580 | 0.2487 | 0.2477 | 0.3211 | 0.0573 | 0.0573 | 0.3288 | 0.3288 | 0.9197 | 2.1561 |
| GenePT-ridge | 0.2311 | 0.2310 | 0.2316 | 0.2085 | 0.0776 | 0.0776 | 0.2690 | 0.2690 | 0.9310 | 2.1095 |
| Geneformer-v2-ridge | 0.2156 | 0.2043 | 0.2046 | 0.2034 | 0.0611 | 0.0611 | 0.3655 | 0.3655 | 0.8996 | 1.8352 |
| MID | 0.5368 | 0.5274 | 0.5271 | 0.5492 | 0.0531 | 0.0531 | 0.5136 | 0.5136 | 0.8908 | 2.0214 |
| MIN | 0.3401 | 0.3380 | 0.3404 | 0.1720 | 0.0520 | 0.0520 | 0.5128 | 0.5128 | 0.9033 | 1.8810 |
| Opal-v1-API-K562 | 0.5388 | 0.5274 | 0.5271 | 0.5492 | 0.0543 | 0.0543 | 0.5164 | 0.5164 | 0.8901 | 2.0245 |
| UCE-33L-ridge | 0.2058 | 0.1937 | 0.1943 | 0.1767 | 0.0489 | 0.0489 | 0.3199 | 0.3199 | 0.8855 | 1.9295 |
| scFoundation-ridge | 0.2072 | 0.1989 | 0.2002 | 0.1123 | 0.0569 | 0.0569 | 0.3417 | 0.3417 | 0.8663 | 1.8202 |
| scGPT-human-ridge | 0.2133 | 0.2140 | 0.2130 | 0.2843 | 0.0571 | 0.0571 | 0.3521 | 0.3521 | 0.9037 | 1.9817 |
| scGPT-pancancer-ridge | 0.2139 | 0.2120 | 0.2117 | 0.2529 | 0.0681 | 0.0681 | 0.3545 | 0.3545 | 0.8880 | 1.9484 |
| scPRINT-ridge | 0.2023 | 0.2036 | 0.2027 | 0.2800 | 0.0693 | 0.0693 | 0.3391 | 0.3391 | 0.9171 | 2.0900 |

Historical few-shot scores only for `FS_EMB_GenePT`, `FS_EMB_Geneformer`, `FS_EMB_scGPT`, `FS_GBM`, `FS_GRAPH`, `FS_LIN5x`, `FS_MLP`, `NET_ATT`, `NET_MLP`.

##### Measured pairs, k = 50

| method | MSE | unseen MSE | one unseen MSE | both unseen MSE | synergy precision | synergy recall | buffering precision | buffering recall | 90% coverage | mean interval width |
|---|---|---|---|---|---|---|---|---|---|---|
| ADD | 0.9366 | 0.9099 | 0.9089 | 1.1744 | 0.0507 | 0.0507 | 0.0186 | 0.0186 | 0.9122 | 2.5315 |
| ESM2-ridge | 0.1580 | 0.1721 | 0.1720 | 0.1819 | 0.0608 | 0.0608 | 0.3314 | 0.3314 | 0.9258 | 1.6201 |
| FS_LIN5_lam | 0.0658 | 0.0627 | 0.0627 | 0.0487 | 0.0788 | 0.0788 | 0.5613 | 0.5613 | 0.9087 | 0.9753 |
| GeneCompass-ridge | 0.2066 | 0.1914 | 0.1911 | 0.2528 | 0.0612 | 0.0612 | 0.3298 | 0.3298 | 0.9060 | 1.8132 |
| GenePT-ridge | 0.1626 | 0.1675 | 0.1675 | 0.1744 | 0.0597 | 0.0597 | 0.3202 | 0.3202 | 0.9478 | 1.9082 |
| Geneformer-v2-ridge | 0.2003 | 0.1971 | 0.1973 | 0.1402 | 0.0533 | 0.0533 | 0.3235 | 0.3235 | 0.9320 | 1.9632 |
| MID | 0.5368 | 0.5269 | 0.5268 | 0.5538 | 0.0531 | 0.0531 | 0.5130 | 0.5130 | 0.8997 | 2.0481 |
| MIN | 0.3400 | 0.3467 | 0.3474 | 0.1750 | 0.0520 | 0.0520 | 0.5124 | 0.5124 | 0.8999 | 1.8331 |
| Opal-v1-API-K562 | 0.5388 | 0.5269 | 0.5268 | 0.5538 | 0.0543 | 0.0543 | 0.5159 | 0.5159 | 0.9022 | 2.0592 |
| UCE-33L-ridge | 0.1584 | 0.1534 | 0.1535 | 0.1241 | 0.0536 | 0.0536 | 0.3446 | 0.3446 | 0.9246 | 1.6863 |
| scFoundation-ridge | 0.1845 | 0.1829 | 0.1831 | 0.1165 | 0.0611 | 0.0611 | 0.3427 | 0.3427 | 0.9149 | 1.7314 |
| scGPT-human-ridge | 0.1877 | 0.1899 | 0.1899 | 0.1655 | 0.0647 | 0.0647 | 0.3138 | 0.3138 | 0.9355 | 1.8015 |
| scGPT-pancancer-ridge | 0.2096 | 0.2083 | 0.2083 | 0.1958 | 0.0612 | 0.0612 | 0.3055 | 0.3055 | 0.9157 | 1.6957 |
| scPRINT-ridge | 0.1798 | 0.1784 | 0.1781 | 0.2367 | 0.0713 | 0.0713 | 0.3170 | 0.3170 | 0.9058 | 1.5773 |

Historical few-shot scores only for `FS_EMB_GenePT`, `FS_EMB_Geneformer`, `FS_EMB_scGPT`, `FS_GBM`, `FS_GRAPH`, `FS_LIN5x`, `FS_MLP`, `NET_ATT`, `NET_MLP`.

#### Retrospective SHEN26

##### Measured pairs, k = 0

| method | MSE | unseen MSE | one unseen MSE | both unseen MSE | synergy precision | synergy recall | buffering precision | buffering recall | 90% coverage | mean interval width |
|---|---|---|---|---|---|---|---|---|---|---|
| ADD | 0.2529 | 0.1867 | 0.1656 | 0.2225 | 0.0385 | 0.0385 | 0.0641 | 0.0641 | 0.6183 † | 0.7602 † |
| ESM2-ridge | 0.2615 | 0.1904 | 0.1820 | 0.2045 | 0.1154 | 0.1154 | 0.1667 | 0.1667 | 0.5686 † | 0.6678 † |
| GeneCompass-ridge | 0.2686 | 0.1990 | 0.1952 | 0.2054 | 0.1282 | 0.1282 | 0.2564 | 0.2564 | 0.4817 † | 0.5634 † |
| GenePT-ridge | 0.2877 | 0.2042 | 0.1939 | 0.2218 | 0.0256 | 0.0256 | 0.1923 | 0.1923 | 0.5778 † | 0.7318 † |
| Geneformer-v2-ridge | 0.2765 | 0.1992 | 0.1959 | 0.2047 | 0.1410 | 0.1410 | 0.2308 | 0.2308 | 0.4673 † | 0.5541 † |
| MID | 0.2458 | 0.1620 | 0.1505 | 0.1813 | 0.2436 | 0.2436 | 0.2821 | 0.2821 | 0.4902 † | 0.5565 † |
| MIN | 0.2892 | 0.1777 | 0.1754 | 0.1815 | 0.2436 | 0.2436 | 0.2821 | 0.2821 | 0.3301 † | 0.4059 † |
| Opal-v1-API-K562 | 0.2458 | 0.1620 | 0.1505 | 0.1813 | 0.2436 | 0.2436 | 0.2821 | 0.2821 | 0.4869 † | 0.5519 † |
| UCE-33L-ridge | 0.2808 | 0.1995 | 0.1965 | 0.2045 | 0.1923 | 0.1923 | 0.2051 | 0.2051 | 0.4556 † | 0.5274 † |
| scFoundation-ridge | 0.2777 | 0.1984 | 0.1960 | 0.2025 | 0.1667 | 0.1667 | 0.2436 | 0.2436 | 0.4425 † | 0.4995 † |
| scGPT-human-ridge | 0.2686 | 0.1974 | 0.1844 | 0.2193 | 0.1538 | 0.1538 | 0.2308 | 0.2308 | 0.5098 † | 0.6067 † |
| scGPT-pancancer-ridge | 0.2638 | 0.1920 | 0.1835 | 0.2064 | 0.1282 | 0.1282 | 0.2308 | 0.2308 | 0.5203 † | 0.6062 † |
| scPRINT-ridge | 0.2538 | 0.1774 | 0.1654 | 0.1976 | 0.0897 | 0.0897 | 0.2179 | 0.2179 | 0.5105 † | 0.5793 † |

##### Measured pairs, k = 5

| method | MSE | unseen MSE | one unseen MSE | both unseen MSE | synergy precision | synergy recall | buffering precision | buffering recall | 90% coverage | mean interval width |
|---|---|---|---|---|---|---|---|---|---|---|
| ADD | 0.2528 | 0.1868 | 0.1656 | 0.2227 | 0.0392 | 0.0392 | 0.0655 | 0.0655 | 0.6185 † | 0.7602 † |
| ESM2-ridge | 0.3086 | 0.2408 | 0.2285 | 0.2617 | 0.0834 | 0.0834 | 0.1421 | 0.1421 | 0.4701 † | 0.6192 † |
| FS_LIN5_lam | 0.4145 | 0.3479 | 0.3978 | 0.2637 | 0.2142 | 0.2142 | 0.2232 | 0.2232 | 0.2537 † | 0.3022 † |
| GeneCompass-ridge | 0.2803 | 0.2147 | 0.2094 | 0.2237 | 0.0837 | 0.0837 | 0.1761 | 0.1761 | 0.4668 † | 0.5702 † |
| GenePT-ridge | 0.3277 | 0.2531 | 0.2348 | 0.2840 | 0.0384 | 0.0384 | 0.1358 | 0.1358 | 0.4746 † | 0.6394 † |
| Geneformer-v2-ridge | 0.2944 | 0.2210 | 0.2113 | 0.2374 | 0.0850 | 0.0850 | 0.1650 | 0.1650 | 0.4489 † | 0.5663 † |
| MID | 0.2457 | 0.1620 | 0.1505 | 0.1815 | 0.2384 | 0.2384 | 0.2784 | 0.2784 | 0.4905 † | 0.5565 † |
| MIN | 0.2891 | 0.1776 | 0.1753 | 0.1815 | 0.2384 | 0.2384 | 0.2784 | 0.2784 | 0.3304 † | 0.4059 † |
| Opal-v1-API-K562 | 0.2457 | 0.1620 | 0.1505 | 0.1815 | 0.2384 | 0.2384 | 0.2784 | 0.2784 | 0.4872 † | 0.5519 † |
| UCE-33L-ridge | 0.3258 | 0.2485 | 0.2470 | 0.2510 | 0.0853 | 0.0853 | 0.1505 | 0.1505 | 0.4181 † | 0.5529 † |
| scFoundation-ridge | 0.2847 | 0.2111 | 0.2074 | 0.2174 | 0.0966 | 0.0966 | 0.1700 | 0.1700 | 0.4129 † | 0.4965 † |
| scGPT-human-ridge | 0.2980 | 0.2270 | 0.2165 | 0.2446 | 0.0942 | 0.0942 | 0.1639 | 0.1639 | 0.4645 † | 0.5927 † |
| scGPT-pancancer-ridge | 0.2989 | 0.2224 | 0.2171 | 0.2312 | 0.0842 | 0.0842 | 0.1595 | 0.1595 | 0.4749 † | 0.6031 † |
| scPRINT-ridge | 0.2995 | 0.2288 | 0.2181 | 0.2470 | 0.0784 | 0.0784 | 0.1574 | 0.1574 | 0.4186 † | 0.5329 † |

##### Measured pairs, k = 20

| method | MSE | unseen MSE | one unseen MSE | both unseen MSE | synergy precision | synergy recall | buffering precision | buffering recall | 90% coverage | mean interval width |
|---|---|---|---|---|---|---|---|---|---|---|
| ADD | 0.2526 | 0.1875 | 0.1666 | 0.2228 | 0.0429 | 0.0429 | 0.0637 | 0.0637 | 0.9068 | 1.8450 |
| ESM2-ridge | 0.5381 | 0.4650 | 0.4493 | 0.4915 | 0.0789 | 0.0789 | 0.1032 | 0.1032 | 0.9082 | 2.3638 |
| FS_LIN5_lam | 0.2657 | 0.1835 | 0.1964 | 0.1619 | 0.2508 | 0.2508 | 0.2018 | 0.2018 | 0.9209 | 2.4840 |
| GeneCompass-ridge | 0.5083 | 0.4293 | 0.4257 | 0.4355 | 0.0750 | 0.0750 | 0.1074 | 0.1074 | 0.9084 | 2.3537 |
| GenePT-ridge | 0.5715 | 0.5202 | 0.4888 | 0.5730 | 0.0624 | 0.0624 | 0.1034 | 0.1034 | 0.9072 | 2.4748 |
| Geneformer-v2-ridge | 0.5382 | 0.4655 | 0.4536 | 0.4856 | 0.0511 | 0.0511 | 0.0937 | 0.0937 | 0.9048 | 2.2809 |
| MID | 0.2455 | 0.1625 | 0.1511 | 0.1816 | 0.2484 | 0.2484 | 0.2829 | 0.2829 | 0.9089 | 1.8068 |
| MIN | 0.2888 | 0.1779 | 0.1757 | 0.1817 | 0.2484 | 0.2484 | 0.2829 | 0.2829 | 0.9112 | 1.9192 |
| Opal-v1-API-K562 | 0.2455 | 0.1625 | 0.1511 | 0.1816 | 0.2484 | 0.2484 | 0.2829 | 0.2829 | 0.9089 | 1.8068 |
| UCE-33L-ridge | 0.5136 | 0.4171 | 0.4155 | 0.4195 | 0.0753 | 0.0753 | 0.1166 | 0.1166 | 0.9022 | 2.3814 |
| scFoundation-ridge | 0.4967 | 0.4142 | 0.4107 | 0.4202 | 0.0732 | 0.0732 | 0.0989 | 0.0989 | 0.9166 | 2.3907 |
| scGPT-human-ridge | 0.4992 | 0.4197 | 0.4163 | 0.4253 | 0.0824 | 0.0824 | 0.1124 | 0.1124 | 0.9116 | 2.3637 |
| scGPT-pancancer-ridge | 0.5028 | 0.4052 | 0.4049 | 0.4054 | 0.0779 | 0.0779 | 0.1055 | 0.1055 | 0.9062 | 2.2365 |
| scPRINT-ridge | 0.5045 | 0.4373 | 0.4280 | 0.4531 | 0.0803 | 0.0803 | 0.1008 | 0.1008 | 0.9171 | 2.4800 |
