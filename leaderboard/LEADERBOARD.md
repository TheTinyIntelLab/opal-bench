# Opal-Bench leaderboard

[Leaderboard views](#leaderboard-views) · [Machine-readable results](external-results.json) · [Audit](external-audit.json)

CellGemma was built to predict gene expression. Its preregistered adaptation targets growth and is awaiting GPU precomputation. [Registration and SHA-256](../PREREG_EXTERNAL.sha256.json)

<!-- begin generated external comparison -->

## Registered external comparison

24 registered methods, 17 rebuilt development labs, and k = 0, 5, 10, 20, 50 on every main track.

## Leaderboard views

<details>
<summary>Overall score</summary>

Each method contributes its k-shot MSE / MID on the locked test and retrospective SHEN26 at k = 5, 10, 20 and 50. The eight ratios receive equal weight. Pass all eight evaluations to receive a rank.

`Opal-Bench score = 100 / geometric_mean(the eight MSE / MID ratios)`

Higher is better. A ratio of 1.000 in every cell gives 100 points. The track columns show each holdout's geometric mean across the four budgets. Equal displayed scores share a rank. Development, zero-shot, supplemental and historical results appear in the detailed tables.

Setting aside the calibrated ADD, MIN and MID rules, the top three by overall score are Singles-ridge, NG-MC and UCE-33L-ridge, in that order.

The scoring formula was defined after the registered round. No method pair reached Holm significance on either holdout at any individual budget. [Scoring code](../tools/external_report.py) · [Full-precision scores](external-results.json)

- Locked test. Noise ceiling (replicate MSE / MID, k = 0). 0.135 over 9 of 31 units.
- SHEN26. Noise ceiling (replicate MSE / MID, k = 0). 0.258 over 2 of 2 units.

| Rank | Method | Opal-Bench score ↑ | Locked test MSE / MID ↓ | SHEN26 MSE / MID ↓ |
| ---: | --- | ---: | ---: | ---: |
| 1 | ADD | 123.215 | 0.589 | 1.119 |
| 2 | MID | 122.780 | 0.598 | 1.110 |
| 3 | Singles-ridge | 121.073 | 0.607 | 1.125 |
| 4 | NG-MC | 119.409 | 0.612 | 1.147 |
| 5 | UCE-33L-ridge | 118.796 | 0.625 | 1.133 |
| 6 | MIN | 118.277 | 0.642 | 1.113 |
| 7 | Opal-v1-API-K562 | 117.847 | 0.649 | 1.110 |
| 8 | scFoundation-ridge | 117.460 | 0.634 | 1.142 |
| 9 | Geneformer-v2-ridge | 115.998 | 0.655 | 1.134 |
| 10 | FS_LIN5_lam | 115.143 | 0.667 | 1.131 |
| 11 | GeneCompass-ridge | 112.605 | 0.688 | 1.145 |
| 12 | scGPT-pancancer-ridge | 111.919 | 0.690 | 1.157 |
| 13 | scGPT-human-ridge | 111.699 | 0.687 | 1.167 |
| 14 | scPRINT-ridge | 106.388 | 0.747 | 1.183 |
| 15 | scBIG-module-ridge | 105.818 | 0.783 | 1.140 |
| 16 | Geneformer-104M-ridge | 105.586 | 0.778 | 1.152 |
| 17 | scGPT-PCA-ridge | 104.551 | 0.769 | 1.190 |
| 18 | ESM2-ridge | 104.078 | 0.756 | 1.221 |
| 19 | AE-Linear | 102.954 | 0.751 | 1.256 |
| 20 | NetProp | 100.061 | 0.999 | 1.000 |
| 21 | GenePT-ridge | 94.758 | 0.834 | 1.335 |
| 22 | DeKegel-RF | 89.913 | 1.042 | 1.188 |
| 23 | GenePert | 78.119 | 1.119 | 1.464 |
| 24 | GEARS-fitness | 66.982 | 1.596 | 1.396 |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

**Conflict of interest.** The Tiny Intelligence Lab developed Opal-Bench and Opal-v1-API-K562. The team had seen every public track before this round. Outside entrants may have had less access.

The sole researcher completed the locked test attempt under the retrospective protocol. Independent validation was unavailable.

The sole researcher completed the SHEN26 attempt under the retrospective protocol. Independent validation was unavailable.

The [machine-readable report](external-results.json) contains full-precision estimates, method input receipts and the Holm-adjusted p-value for every evaluated method pair.

Point ranks use the displayed three-decimal score. Equal displayed scores share a rank. The Holm-adjusted test uses full-precision paired lab errors. A singleton cohort has no sampling interval.

The 17-lab development comparison uses exact two-sided sign flips as of the 2026-11-29 reporting amendment. This uses the original saved errors and bootstrap intervals.

## Registered development and holdout evaluation

<details>
<summary>Development, k = 0 (zero-shot)</summary>

Noise ceiling (replicate MSE / MID). Unavailable for this aggregation.

17 labs, 17 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| MID | 1 | 1.000 [1.000, 1.000] |  |
| NetProp | 1 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | 3 | 1.011 [1.003, 1.022] | indistinguishable |
| MIN | 4 | 1.206 [0.928, 1.617] | indistinguishable |
| ADD | 5 | 1.318 [0.968, 1.770] | indistinguishable |
| NG-MC | 6 | 1.415 [1.023, 1.923] | indistinguishable |
| Geneformer-104M-ridge | 7 | 1.512 [1.095, 2.072] | indistinguishable |
| scGPT-PCA-ridge | 8 | 1.570 [1.128, 2.164] | indistinguishable |
| AE-Linear | 9 | 1.619 [1.168, 2.191] | indistinguishable |
| Singles-ridge | 10 | 1.658 [1.199, 2.395] | indistinguishable |
| scBIG-module-ridge | 11 | 1.727 [1.236, 2.506] | indistinguishable |
| scFoundation-ridge | 12 | 1.821 [1.355, 2.509] | indistinguishable |
| GeneCompass-ridge | 13 | 1.831 [1.357, 2.553] | indistinguishable |
| UCE-33L-ridge | 14 | 1.837 [1.371, 2.537] | indistinguishable |
| GEARS-fitness | 15 | 1.857 [1.272, 2.860] | indistinguishable |
| scGPT-human-ridge | 16 | 1.881 [1.379, 2.644] | indistinguishable |
| Geneformer-v2-ridge | 17 | 1.892 [1.402, 2.654] | indistinguishable |
| scGPT-pancancer-ridge | 18 | 1.895 [1.388, 2.666] | indistinguishable |
| ESM2-ridge | 19 | 1.914 [1.413, 2.632] | indistinguishable |
| scPRINT-ridge | 20 | 1.981 [1.413, 2.879] | indistinguishable |
| GenePert | 21 | 2.007 [1.337, 2.918] | indistinguishable |
| GenePT-ridge | 22 | 2.139 [1.507, 3.155] |  |
| DeKegel-RF | 23 | 2.347 [1.423, 3.824] | indistinguishable |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Development, k = 5</summary>

Noise ceiling (replicate MSE / MID). Unavailable for this aggregation.

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| MID | k-shot | 1 | 0.810 [0.529, 1.139] |  |
| ADD | k-shot | 2 | 0.821 [0.511, 1.194] | indistinguishable |
| Opal-v1-API-K562 | k-shot | 3 | 0.831 [0.542, 1.166] | indistinguishable |
| Singles-ridge | k-shot | 4 | 0.878 [0.596, 1.208] | indistinguishable |
| MIN | k-shot | 5 | 0.908 [0.637, 1.236] | indistinguishable |
| UCE-33L-ridge | k-shot | 6 | 0.930 [0.637, 1.274] | indistinguishable |
| scFoundation-ridge | k-shot | 7 | 0.942 [0.644, 1.284] | indistinguishable |
| scBIG-module-ridge | k-shot | 8 | 0.972 [0.675, 1.313] | indistinguishable |
| FS_LIN5_lam | k-shot | 9 | 0.976 [0.670, 1.345] | indistinguishable |
| GeneCompass-ridge | k-shot | 10 | 0.977 [0.693, 1.311] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 11 | 0.990 [0.684, 1.349] | indistinguishable |
| NetProp | k-shot | 12 | 0.999 [0.997, 1.000] | indistinguishable |
| MID | frozen | 13 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 13 | 1.000 [1.000, 1.000] | indistinguishable |
| NG-MC | k-shot | 15 | 1.003 [0.696, 1.392] | indistinguishable |
| Opal-v1-API-K562 | frozen | 16 | 1.011 [1.003, 1.022] | indistinguishable |
| scGPT-human-ridge | k-shot | 17 | 1.023 [0.720, 1.386] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 18 | 1.027 [0.707, 1.406] |  |
| scGPT-pancancer-ridge | k-shot | 19 | 1.031 [0.727, 1.399] | indistinguishable |
| scPRINT-ridge | k-shot | 20 | 1.110 [0.792, 1.498] | indistinguishable |
| AE-Linear | k-shot | 21 | 1.116 [0.826, 1.467] | indistinguishable |
| ESM2-ridge | k-shot | 22 | 1.123 [0.793, 1.523] | indistinguishable |
| scGPT-PCA-ridge | k-shot | 23 | 1.127 [0.832, 1.498] | indistinguishable |
| MIN | frozen | 24 | 1.207 [0.928, 1.617] | indistinguishable |
| GenePT-ridge | k-shot | 25 | 1.220 [0.890, 1.622] | indistinguishable |
| ADD | frozen | 26 | 1.317 [0.968, 1.769] | indistinguishable |
| NG-MC | frozen | 27 | 1.415 [1.023, 1.923] | indistinguishable |
| Geneformer-104M-ridge | frozen | 28 | 1.512 [1.095, 2.071] | indistinguishable |
| GenePert | k-shot | 29 | 1.530 [1.158, 2.030] |  |
| scGPT-PCA-ridge | frozen | 30 | 1.570 [1.128, 2.163] | indistinguishable |
| AE-Linear | frozen | 31 | 1.619 [1.168, 2.192] | indistinguishable |
| DeKegel-RF | k-shot | 32 | 1.629 [1.128, 2.368] | indistinguishable |
| Singles-ridge | frozen | 33 | 1.658 [1.199, 2.396] | indistinguishable |
| scBIG-module-ridge | frozen | 34 | 1.727 [1.236, 2.505] | indistinguishable |
| GEARS-fitness | k-shot | 35 | 1.782 [1.297, 2.496] | indistinguishable |
| scFoundation-ridge | frozen | 36 | 1.821 [1.355, 2.508] | indistinguishable |
| GeneCompass-ridge | frozen | 37 | 1.830 [1.357, 2.552] | indistinguishable |
| UCE-33L-ridge | frozen | 38 | 1.837 [1.371, 2.537] | indistinguishable |
| GEARS-fitness | frozen | 39 | 1.857 [1.272, 2.860] | indistinguishable |
| scGPT-human-ridge | frozen | 40 | 1.881 [1.379, 2.644] | indistinguishable |
| Geneformer-v2-ridge | frozen | 41 | 1.892 [1.402, 2.654] | indistinguishable |
| scGPT-pancancer-ridge | frozen | 42 | 1.894 [1.388, 2.666] | indistinguishable |
| ESM2-ridge | frozen | 43 | 1.914 [1.413, 2.631] | indistinguishable |
| scPRINT-ridge | frozen | 44 | 1.980 [1.413, 2.879] | indistinguishable |
| GenePert | frozen | 45 | 2.006 [1.337, 2.917] | indistinguishable |
| GenePT-ridge | frozen | 46 | 2.139 [1.507, 3.155] | indistinguishable |
| DeKegel-RF | frozen | 47 | 2.346 [1.423, 3.823] | indistinguishable |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Development, k = 10</summary>

Noise ceiling (replicate MSE / MID). Unavailable for this aggregation.

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| ADD | k-shot | 1 | 0.668 [0.420, 0.931] |  |
| MID | k-shot | 2 | 0.674 [0.434, 0.924] | indistinguishable |
| Singles-ridge | k-shot | 3 | 0.682 [0.440, 0.936] | indistinguishable |
| Opal-v1-API-K562 | k-shot | 4 | 0.693 [0.444, 0.953] | indistinguishable |
| MIN | k-shot | 5 | 0.714 [0.485, 0.963] | indistinguishable |
| FS_LIN5_lam | k-shot | 6 | 0.724 [0.495, 0.969] | indistinguishable |
| UCE-33L-ridge | k-shot | 7 | 0.725 [0.485, 0.977] | indistinguishable |
| scFoundation-ridge | k-shot | 8 | 0.738 [0.494, 0.991] | indistinguishable |
| scBIG-module-ridge | k-shot | 9 | 0.776 [0.535, 1.035] | indistinguishable |
| GeneCompass-ridge | k-shot | 10 | 0.782 [0.540, 1.037] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 11 | 0.783 [0.529, 1.049] | indistinguishable |
| scGPT-human-ridge | k-shot | 12 | 0.825 [0.588, 1.088] | indistinguishable |
| NG-MC | k-shot | 13 | 0.838 [0.601, 1.107] |  |
| scGPT-pancancer-ridge | k-shot | 13 | 0.838 [0.586, 1.117] |  |
| Geneformer-104M-ridge | k-shot | 15 | 0.849 [0.600, 1.134] |  |
| scPRINT-ridge | k-shot | 16 | 0.893 [0.632, 1.188] |  |
| AE-Linear | k-shot | 17 | 0.908 [0.676, 1.166] |  |
| ESM2-ridge | k-shot | 18 | 0.922 [0.651, 1.230] |  |
| scGPT-PCA-ridge | k-shot | 19 | 0.956 [0.727, 1.215] |  |
| GenePT-ridge | k-shot | 20 | 0.977 [0.700, 1.299] | indistinguishable |
| NetProp | k-shot | 21 | 0.997 [0.994, 1.000] | indistinguishable |
| MID | frozen | 22 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 22 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | frozen | 24 | 1.011 [1.003, 1.022] | indistinguishable |
| MIN | frozen | 25 | 1.207 [0.929, 1.617] | indistinguishable |
| GenePert | k-shot | 26 | 1.256 [0.956, 1.660] |  |
| ADD | frozen | 27 | 1.317 [0.968, 1.770] | indistinguishable |
| DeKegel-RF | k-shot | 28 | 1.409 [1.002, 2.040] | indistinguishable |
| NG-MC | frozen | 29 | 1.416 [1.024, 1.924] | indistinguishable |
| GEARS-fitness | k-shot | 30 | 1.498 [1.106, 2.087] | indistinguishable |
| Geneformer-104M-ridge | frozen | 31 | 1.512 [1.095, 2.072] | indistinguishable |
| scGPT-PCA-ridge | frozen | 32 | 1.570 [1.128, 2.165] | indistinguishable |
| AE-Linear | frozen | 33 | 1.619 [1.168, 2.191] | indistinguishable |
| Singles-ridge | frozen | 34 | 1.658 [1.199, 2.395] | indistinguishable |
| scBIG-module-ridge | frozen | 35 | 1.727 [1.236, 2.506] | indistinguishable |
| scFoundation-ridge | frozen | 36 | 1.821 [1.355, 2.509] | indistinguishable |
| GeneCompass-ridge | frozen | 37 | 1.831 [1.357, 2.553] | indistinguishable |
| UCE-33L-ridge | frozen | 38 | 1.837 [1.371, 2.537] | indistinguishable |
| GEARS-fitness | frozen | 39 | 1.858 [1.273, 2.860] | indistinguishable |
| scGPT-human-ridge | frozen | 40 | 1.881 [1.379, 2.643] | indistinguishable |
| Geneformer-v2-ridge | frozen | 41 | 1.892 [1.402, 2.655] | indistinguishable |
| scGPT-pancancer-ridge | frozen | 42 | 1.895 [1.388, 2.667] | indistinguishable |
| ESM2-ridge | frozen | 43 | 1.914 [1.413, 2.633] | indistinguishable |
| scPRINT-ridge | frozen | 44 | 1.981 [1.414, 2.878] | indistinguishable |
| GenePert | frozen | 45 | 2.006 [1.337, 2.917] | indistinguishable |
| GenePT-ridge | frozen | 46 | 2.139 [1.507, 3.155] | indistinguishable |
| DeKegel-RF | frozen | 47 | 2.347 [1.423, 3.825] | indistinguishable |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Development, k = 20</summary>

Noise ceiling (replicate MSE / MID). Unavailable for this aggregation.

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| MID | k-shot | 1 | 0.532 [0.338, 0.737] |  |
| ADD | k-shot | 2 | 0.536 [0.337, 0.748] | indistinguishable |
| MIN | k-shot | 3 | 0.538 [0.345, 0.744] | indistinguishable |
| Singles-ridge | k-shot | 4 | 0.541 [0.344, 0.751] | indistinguishable |
| FS_LIN5_lam | k-shot | 5 | 0.545 [0.353, 0.752] | indistinguishable |
| Opal-v1-API-K562 | k-shot | 6 | 0.549 [0.346, 0.764] | indistinguishable |
| UCE-33L-ridge | k-shot | 7 | 0.575 [0.376, 0.784] | indistinguishable |
| scFoundation-ridge | k-shot | 8 | 0.591 [0.386, 0.808] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 9 | 0.621 [0.415, 0.844] | indistinguishable |
| scBIG-module-ridge | k-shot | 10 | 0.622 [0.424, 0.831] | indistinguishable |
| GeneCompass-ridge | k-shot | 11 | 0.627 [0.435, 0.839] |  |
| scGPT-human-ridge | k-shot | 12 | 0.662 [0.465, 0.894] | indistinguishable |
| scGPT-pancancer-ridge | k-shot | 13 | 0.664 [0.459, 0.906] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 14 | 0.676 [0.478, 0.901] |  |
| NG-MC | k-shot | 15 | 0.686 [0.493, 0.921] |  |
| scPRINT-ridge | k-shot | 16 | 0.723 [0.504, 0.986] |  |
| AE-Linear | k-shot | 17 | 0.728 [0.546, 0.939] |  |
| ESM2-ridge | k-shot | 18 | 0.747 [0.519, 1.013] |  |
| scGPT-PCA-ridge | k-shot | 19 | 0.760 [0.572, 0.978] |  |
| GenePT-ridge | k-shot | 20 | 0.791 [0.560, 1.070] | indistinguishable |
| NetProp | k-shot | 21 | 0.995 [0.988, 0.999] | indistinguishable |
| MID | frozen | 22 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 22 | 1.000 [1.000, 1.000] | indistinguishable |
| GenePert | k-shot | 24 | 1.010 [0.747, 1.359] |  |
| Opal-v1-API-K562 | frozen | 25 | 1.011 [1.003, 1.022] |  |
| DeKegel-RF | k-shot | 26 | 1.140 [0.797, 1.653] | indistinguishable |
| MIN | frozen | 27 | 1.206 [0.928, 1.616] | indistinguishable |
| GEARS-fitness | k-shot | 28 | 1.247 [0.871, 1.792] | indistinguishable |
| ADD | frozen | 29 | 1.317 [0.968, 1.771] | indistinguishable |
| NG-MC | frozen | 30 | 1.415 [1.022, 1.924] | indistinguishable |
| Geneformer-104M-ridge | frozen | 31 | 1.512 [1.094, 2.071] | indistinguishable |
| scGPT-PCA-ridge | frozen | 32 | 1.570 [1.128, 2.166] | indistinguishable |
| AE-Linear | frozen | 33 | 1.619 [1.167, 2.191] | indistinguishable |
| Singles-ridge | frozen | 34 | 1.658 [1.199, 2.393] | indistinguishable |
| scBIG-module-ridge | frozen | 35 | 1.726 [1.236, 2.505] | indistinguishable |
| scFoundation-ridge | frozen | 36 | 1.820 [1.354, 2.509] |  |
| GeneCompass-ridge | frozen | 37 | 1.830 [1.355, 2.554] |  |
| UCE-33L-ridge | frozen | 38 | 1.836 [1.369, 2.536] |  |
| GEARS-fitness | frozen | 39 | 1.856 [1.273, 2.856] | indistinguishable |
| scGPT-human-ridge | frozen | 40 | 1.880 [1.378, 2.642] |  |
| Geneformer-v2-ridge | frozen | 41 | 1.891 [1.401, 2.653] |  |
| scGPT-pancancer-ridge | frozen | 42 | 1.894 [1.386, 2.666] |  |
| ESM2-ridge | frozen | 43 | 1.913 [1.413, 2.632] |  |
| scPRINT-ridge | frozen | 44 | 1.980 [1.412, 2.879] |  |
| GenePert | frozen | 45 | 2.006 [1.337, 2.916] | indistinguishable |
| GenePT-ridge | frozen | 46 | 2.138 [1.509, 3.154] |  |
| DeKegel-RF | frozen | 47 | 2.347 [1.422, 3.822] | indistinguishable |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Development, k = 50</summary>

Noise ceiling (replicate MSE / MID). Unavailable for this aggregation.

17 labs, 17 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| ADD | k-shot | 1 | 0.456 [0.286, 0.642] |  |
| Singles-ridge | k-shot | 2 | 0.457 [0.287, 0.643] | indistinguishable |
| MID | k-shot | 3 | 0.458 [0.288, 0.643] | indistinguishable |
| MIN | k-shot | 4 | 0.461 [0.292, 0.647] | indistinguishable |
| FS_LIN5_lam | k-shot | 5 | 0.463 [0.295, 0.648] | indistinguishable |
| Opal-v1-API-K562 | k-shot | 6 | 0.476 [0.299, 0.673] | indistinguishable |
| UCE-33L-ridge | k-shot | 7 | 0.486 [0.312, 0.671] | indistinguishable |
| scFoundation-ridge | k-shot | 8 | 0.501 [0.320, 0.692] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 9 | 0.531 [0.350, 0.727] | indistinguishable |
| scBIG-module-ridge | k-shot | 10 | 0.533 [0.361, 0.717] | indistinguishable |
| GeneCompass-ridge | k-shot | 10 | 0.533 [0.365, 0.715] | indistinguishable |
| scGPT-human-ridge | k-shot | 12 | 0.564 [0.387, 0.765] | indistinguishable |
| scGPT-pancancer-ridge | k-shot | 13 | 0.572 [0.389, 0.778] |  |
| Geneformer-104M-ridge | k-shot | 14 | 0.588 [0.412, 0.793] |  |
| NG-MC | k-shot | 15 | 0.595 [0.421, 0.811] |  |
| scPRINT-ridge | k-shot | 16 | 0.622 [0.430, 0.858] |  |
| AE-Linear | k-shot | 17 | 0.626 [0.461, 0.815] |  |
| ESM2-ridge | k-shot | 18 | 0.631 [0.431, 0.864] |  |
| scGPT-PCA-ridge | k-shot | 19 | 0.655 [0.488, 0.850] |  |
| GenePT-ridge | k-shot | 20 | 0.672 [0.470, 0.916] | indistinguishable |
| GenePert | k-shot | 21 | 0.889 [0.644, 1.213] |  |
| NetProp | k-shot | 22 | 0.988 [0.973, 0.998] |  |
| MID | frozen | 23 | 1.000 [1.000, 1.000] |  |
| NetProp | frozen | 23 | 1.000 [1.000, 1.000] |  |
| DeKegel-RF | k-shot | 25 | 1.003 [0.684, 1.468] | indistinguishable |
| Opal-v1-API-K562 | frozen | 26 | 1.011 [1.003, 1.022] |  |
| GEARS-fitness | k-shot | 27 | 1.091 [0.746, 1.587] | indistinguishable |
| MIN | frozen | 28 | 1.206 [0.928, 1.616] |  |
| ADD | frozen | 29 | 1.318 [0.969, 1.769] | indistinguishable |
| NG-MC | frozen | 30 | 1.413 [1.023, 1.918] | indistinguishable |
| Geneformer-104M-ridge | frozen | 31 | 1.512 [1.095, 2.071] |  |
| scGPT-PCA-ridge | frozen | 32 | 1.571 [1.128, 2.163] |  |
| AE-Linear | frozen | 33 | 1.620 [1.169, 2.191] |  |
| Singles-ridge | frozen | 34 | 1.659 [1.200, 2.398] | indistinguishable |
| scBIG-module-ridge | frozen | 35 | 1.729 [1.238, 2.506] |  |
| scFoundation-ridge | frozen | 36 | 1.822 [1.357, 2.509] |  |
| GeneCompass-ridge | frozen | 37 | 1.832 [1.358, 2.554] |  |
| UCE-33L-ridge | frozen | 38 | 1.838 [1.372, 2.537] |  |
| GEARS-fitness | frozen | 39 | 1.857 [1.274, 2.854] | indistinguishable |
| scGPT-human-ridge | frozen | 40 | 1.882 [1.380, 2.645] |  |
| Geneformer-v2-ridge | frozen | 41 | 1.893 [1.403, 2.655] |  |
| scGPT-pancancer-ridge | frozen | 42 | 1.896 [1.390, 2.667] |  |
| ESM2-ridge | frozen | 43 | 1.916 [1.415, 2.634] |  |
| scPRINT-ridge | frozen | 44 | 1.982 [1.415, 2.882] |  |
| GenePert | frozen | 45 | 2.008 [1.337, 2.918] |  |
| GenePT-ridge | frozen | 46 | 2.140 [1.509, 3.156] |  |
| DeKegel-RF | frozen | 47 | 2.348 [1.425, 3.825] |  |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Locked test, k = 0 (zero-shot)</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.135 over 9 of 31 units.

4 labs, 31 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| MID | 1 | 1.000 [1.000, 1.000] |  |
| NetProp | 1 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | 3 | 1.064 [1.000, 1.190] | indistinguishable |
| MIN | 4 | 1.123 [0.604, 2.143] | indistinguishable |
| ADD | 5 | 1.281 [0.594, 2.282] | indistinguishable |
| NG-MC | 6 | 1.287 [0.601, 2.280] | indistinguishable |
| scGPT-PCA-ridge | 7 | 1.512 [1.021, 2.237] | indistinguishable |
| AE-Linear | 8 | 1.533 [1.020, 2.257] | indistinguishable |
| Geneformer-104M-ridge | 9 | 1.609 [1.129, 2.311] | indistinguishable |
| Singles-ridge | 10 | 1.675 [1.082, 2.451] | indistinguishable |
| scBIG-module-ridge | 11 | 1.813 [1.143, 2.741] | indistinguishable |
| ESM2-ridge | 12 | 1.973 [1.396, 3.339] | indistinguishable |
| GenePT-ridge | 13 | 1.998 [1.393, 3.394] | indistinguishable |
| scPRINT-ridge | 14 | 1.999 [1.430, 3.321] | indistinguishable |
| scGPT-pancancer-ridge | 15 | 2.003 [1.468, 3.274] | indistinguishable |
| scGPT-human-ridge | 16 | 2.033 [1.470, 3.384] | indistinguishable |
| Geneformer-v2-ridge | 17 | 2.064 [1.489, 3.484] | indistinguishable |
| GeneCompass-ridge | 18 | 2.094 [1.496, 3.608] | indistinguishable |
| UCE-33L-ridge | 19 | 2.096 [1.503, 3.585] | indistinguishable |
| scFoundation-ridge | 20 | 2.102 [1.496, 3.632] | indistinguishable |
| DeKegel-RF | 21 | 2.232 [1.473, 3.073] | indistinguishable |
| GEARS-fitness | 22 | 2.309 [1.561, 4.307] | indistinguishable |
| GenePert | 23 | 2.312 [1.376, 3.371] | indistinguishable |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Locked test, k = 5</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.135 over 9 of 31 units.

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| ADD | k-shot | 1 | 0.861 [0.659, 1.136] |  |
| NG-MC | k-shot | 2 | 0.888 [0.666, 1.200] | indistinguishable |
| MID | k-shot | 3 | 0.899 [0.733, 1.153] | indistinguishable |
| Singles-ridge | k-shot | 4 | 0.953 [0.751, 1.206] | indistinguishable |
| Opal-v1-API-K562 | k-shot | 5 | 0.963 [0.763, 1.210] | indistinguishable |
| UCE-33L-ridge | k-shot | 6 | 0.985 [0.759, 1.242] | indistinguishable |
| scFoundation-ridge | k-shot | 7 | 0.996 [0.767, 1.259] | indistinguishable |
| NetProp | k-shot | 8 | 1.000 [1.000, 1.000] | indistinguishable |
| MID | frozen | 8 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 8 | 1.000 [1.000, 1.000] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 11 | 1.023 [0.761, 1.296] | indistinguishable |
| scGPT-human-ridge | k-shot | 12 | 1.056 [0.775, 1.337] | indistinguishable |
| MIN | k-shot | 13 | 1.062 [0.806, 1.380] | indistinguishable |
| Opal-v1-API-K562 | frozen | 14 | 1.064 [1.000, 1.190] | indistinguishable |
| scGPT-pancancer-ridge | k-shot | 14 | 1.064 [0.777, 1.366] | indistinguishable |
| GeneCompass-ridge | k-shot | 16 | 1.102 [0.816, 1.405] | indistinguishable |
| AE-Linear | k-shot | 17 | 1.112 [0.802, 1.478] | indistinguishable |
| MIN | frozen | 18 | 1.123 [0.604, 2.143] | indistinguishable |
| scGPT-PCA-ridge | k-shot | 19 | 1.147 [0.837, 1.511] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 19 | 1.147 [0.837, 1.493] | indistinguishable |
| ESM2-ridge | k-shot | 21 | 1.161 [0.820, 1.508] | indistinguishable |
| scPRINT-ridge | k-shot | 22 | 1.173 [0.835, 1.537] | indistinguishable |
| FS_LIN5_lam | k-shot | 23 | 1.180 [0.832, 1.567] | indistinguishable |
| scBIG-module-ridge | k-shot | 24 | 1.186 [0.840, 1.604] | indistinguishable |
| GenePT-ridge | k-shot | 25 | 1.271 [0.850, 1.737] | indistinguishable |
| ADD | frozen | 26 | 1.281 [0.594, 2.282] | indistinguishable |
| NG-MC | frozen | 27 | 1.287 [0.601, 2.280] | indistinguishable |
| DeKegel-RF | k-shot | 28 | 1.485 [0.871, 2.153] | indistinguishable |
| scGPT-PCA-ridge | frozen | 29 | 1.512 [1.021, 2.237] | indistinguishable |
| AE-Linear | frozen | 30 | 1.532 [1.020, 2.257] | indistinguishable |
| Geneformer-104M-ridge | frozen | 31 | 1.609 [1.129, 2.311] | indistinguishable |
| GenePert | k-shot | 32 | 1.650 [0.956, 2.763] | indistinguishable |
| Singles-ridge | frozen | 33 | 1.675 [1.082, 2.451] | indistinguishable |
| scBIG-module-ridge | frozen | 34 | 1.813 [1.143, 2.741] | indistinguishable |
| ESM2-ridge | frozen | 35 | 1.973 [1.396, 3.339] | indistinguishable |
| GenePT-ridge | frozen | 36 | 1.998 [1.393, 3.394] | indistinguishable |
| scPRINT-ridge | frozen | 37 | 1.999 [1.430, 3.322] | indistinguishable |
| scGPT-pancancer-ridge | frozen | 38 | 2.003 [1.469, 3.274] | indistinguishable |
| scGPT-human-ridge | frozen | 39 | 2.033 [1.470, 3.384] | indistinguishable |
| Geneformer-v2-ridge | frozen | 40 | 2.064 [1.489, 3.484] | indistinguishable |
| GeneCompass-ridge | frozen | 41 | 2.094 [1.496, 3.608] | indistinguishable |
| UCE-33L-ridge | frozen | 42 | 2.096 [1.503, 3.585] | indistinguishable |
| scFoundation-ridge | frozen | 43 | 2.102 [1.496, 3.632] | indistinguishable |
| DeKegel-RF | frozen | 44 | 2.232 [1.473, 3.073] | indistinguishable |
| GEARS-fitness | k-shot | 45 | 2.307 [1.233, 4.412] | indistinguishable |
| GEARS-fitness | frozen | 46 | 2.309 [1.561, 4.307] | indistinguishable |
| GenePert | frozen | 47 | 2.312 [1.376, 3.371] | indistinguishable |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Locked test, k = 10</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.135 over 9 of 31 units.

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| ADD | k-shot | 1 | 0.610 [0.367, 0.959] |  |
| MID | k-shot | 2 | 0.617 [0.366, 0.962] | indistinguishable |
| Singles-ridge | k-shot | 3 | 0.623 [0.367, 0.976] | indistinguishable |
| NG-MC | k-shot | 4 | 0.635 [0.373, 1.029] | indistinguishable |
| UCE-33L-ridge | k-shot | 5 | 0.644 [0.370, 0.997] | indistinguishable |
| scFoundation-ridge | k-shot | 6 | 0.653 [0.372, 1.000] | indistinguishable |
| Opal-v1-API-K562 | k-shot | 7 | 0.668 [0.375, 1.012] | indistinguishable |
| MIN | k-shot | 8 | 0.670 [0.367, 1.031] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 9 | 0.676 [0.372, 1.040] | indistinguishable |
| scGPT-pancancer-ridge | k-shot | 10 | 0.702 [0.374, 1.089] | indistinguishable |
| GeneCompass-ridge | k-shot | 11 | 0.710 [0.374, 1.085] | indistinguishable |
| FS_LIN5_lam | k-shot | 12 | 0.714 [0.374, 1.071] | indistinguishable |
| scGPT-human-ridge | k-shot | 13 | 0.716 [0.376, 1.087] | indistinguishable |
| scPRINT-ridge | k-shot | 14 | 0.775 [0.385, 1.182] | indistinguishable |
| ESM2-ridge | k-shot | 15 | 0.777 [0.383, 1.184] | indistinguishable |
| AE-Linear | k-shot | 16 | 0.778 [0.386, 1.225] | indistinguishable |
| scGPT-PCA-ridge | k-shot | 17 | 0.793 [0.391, 1.236] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 18 | 0.802 [0.401, 1.239] | indistinguishable |
| scBIG-module-ridge | k-shot | 19 | 0.820 [0.404, 1.310] | indistinguishable |
| GenePT-ridge | k-shot | 20 | 0.868 [0.411, 1.380] | indistinguishable |
| NetProp | k-shot | 21 | 1.000 [0.999, 1.000] | indistinguishable |
| MID | frozen | 21 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 21 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | frozen | 24 | 1.064 [1.000, 1.190] | indistinguishable |
| DeKegel-RF | k-shot | 25 | 1.118 [0.452, 1.993] | indistinguishable |
| MIN | frozen | 26 | 1.123 [0.604, 2.144] | indistinguishable |
| GenePert | k-shot | 27 | 1.160 [0.466, 2.318] | indistinguishable |
| ADD | frozen | 28 | 1.281 [0.594, 2.282] | indistinguishable |
| NG-MC | frozen | 29 | 1.287 [0.601, 2.279] | indistinguishable |
| scGPT-PCA-ridge | frozen | 30 | 1.512 [1.021, 2.237] | indistinguishable |
| AE-Linear | frozen | 31 | 1.533 [1.020, 2.257] | indistinguishable |
| Geneformer-104M-ridge | frozen | 32 | 1.609 [1.129, 2.311] | indistinguishable |
| Singles-ridge | frozen | 33 | 1.675 [1.082, 2.451] | indistinguishable |
| GEARS-fitness | k-shot | 34 | 1.694 [0.592, 4.080] | indistinguishable |
| scBIG-module-ridge | frozen | 35 | 1.813 [1.143, 2.741] | indistinguishable |
| ESM2-ridge | frozen | 36 | 1.973 [1.396, 3.340] | indistinguishable |
| GenePT-ridge | frozen | 37 | 1.998 [1.393, 3.394] | indistinguishable |
| scPRINT-ridge | frozen | 38 | 1.999 [1.430, 3.322] | indistinguishable |
| scGPT-pancancer-ridge | frozen | 39 | 2.003 [1.469, 3.274] | indistinguishable |
| scGPT-human-ridge | frozen | 40 | 2.033 [1.470, 3.384] | indistinguishable |
| Geneformer-v2-ridge | frozen | 41 | 2.064 [1.489, 3.484] | indistinguishable |
| GeneCompass-ridge | frozen | 42 | 2.094 [1.496, 3.608] | indistinguishable |
| UCE-33L-ridge | frozen | 43 | 2.096 [1.503, 3.586] | indistinguishable |
| scFoundation-ridge | frozen | 44 | 2.102 [1.496, 3.632] | indistinguishable |
| DeKegel-RF | frozen | 45 | 2.232 [1.473, 3.073] | indistinguishable |
| GEARS-fitness | frozen | 46 | 2.309 [1.561, 4.308] | indistinguishable |
| GenePert | frozen | 47 | 2.312 [1.376, 3.371] | indistinguishable |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Locked test, k = 20</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.135 over 9 of 31 units.

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| Singles-ridge | k-shot | 1 | 0.512 [0.265, 0.841] |  |
| ADD | k-shot | 2 | 0.515 [0.265, 0.840] | indistinguishable |
| MID | k-shot | 3 | 0.516 [0.265, 0.842] | indistinguishable |
| FS_LIN5_lam | k-shot | 4 | 0.523 [0.266, 0.853] | indistinguishable |
| UCE-33L-ridge | k-shot | 5 | 0.527 [0.267, 0.859] | indistinguishable |
| MIN | k-shot | 6 | 0.532 [0.265, 0.865] | indistinguishable |
| scFoundation-ridge | k-shot | 7 | 0.534 [0.266, 0.864] | indistinguishable |
| NG-MC | k-shot | 7 | 0.534 [0.270, 0.894] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 9 | 0.550 [0.267, 0.902] | indistinguishable |
| Opal-v1-API-K562 | k-shot | 10 | 0.558 [0.275, 0.890] | indistinguishable |
| GeneCompass-ridge | k-shot | 11 | 0.573 [0.268, 0.938] | indistinguishable |
| scGPT-human-ridge | k-shot | 12 | 0.577 [0.270, 0.947] | indistinguishable |
| scGPT-pancancer-ridge | k-shot | 13 | 0.593 [0.269, 0.979] | indistinguishable |
| scPRINT-ridge | k-shot | 14 | 0.621 [0.274, 1.022] | indistinguishable |
| ESM2-ridge | k-shot | 15 | 0.644 [0.283, 1.050] | indistinguishable |
| AE-Linear | k-shot | 16 | 0.652 [0.287, 1.102] | indistinguishable |
| scGPT-PCA-ridge | k-shot | 17 | 0.666 [0.290, 1.127] | indistinguishable |
| scBIG-module-ridge | k-shot | 18 | 0.667 [0.294, 1.140] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 19 | 0.679 [0.295, 1.167] | indistinguishable |
| GenePT-ridge | k-shot | 20 | 0.712 [0.301, 1.239] | indistinguishable |
| DeKegel-RF | k-shot | 21 | 0.895 [0.322, 1.677] | indistinguishable |
| GenePert | k-shot | 22 | 0.983 [0.340, 2.168] | indistinguishable |
| NetProp | k-shot | 23 | 0.999 [0.999, 1.000] | indistinguishable |
| MID | frozen | 24 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 24 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | frozen | 26 | 1.064 [1.000, 1.190] | indistinguishable |
| MIN | frozen | 27 | 1.123 [0.604, 2.143] | indistinguishable |
| ADD | frozen | 28 | 1.281 [0.594, 2.283] | indistinguishable |
| NG-MC | frozen | 29 | 1.287 [0.601, 2.280] | indistinguishable |
| GEARS-fitness | k-shot | 30 | 1.383 [0.459, 3.400] | indistinguishable |
| scGPT-PCA-ridge | frozen | 31 | 1.512 [1.021, 2.237] | indistinguishable |
| AE-Linear | frozen | 32 | 1.533 [1.020, 2.257] | indistinguishable |
| Geneformer-104M-ridge | frozen | 33 | 1.609 [1.129, 2.311] | indistinguishable |
| Singles-ridge | frozen | 34 | 1.675 [1.082, 2.451] | indistinguishable |
| scBIG-module-ridge | frozen | 35 | 1.814 [1.143, 2.741] | indistinguishable |
| ESM2-ridge | frozen | 36 | 1.973 [1.396, 3.340] | indistinguishable |
| GenePT-ridge | frozen | 37 | 1.998 [1.393, 3.394] | indistinguishable |
| scPRINT-ridge | frozen | 38 | 1.999 [1.430, 3.322] | indistinguishable |
| scGPT-pancancer-ridge | frozen | 39 | 2.003 [1.468, 3.273] | indistinguishable |
| scGPT-human-ridge | frozen | 40 | 2.033 [1.470, 3.384] | indistinguishable |
| Geneformer-v2-ridge | frozen | 41 | 2.064 [1.489, 3.485] | indistinguishable |
| GeneCompass-ridge | frozen | 42 | 2.094 [1.496, 3.608] | indistinguishable |
| UCE-33L-ridge | frozen | 43 | 2.096 [1.502, 3.585] | indistinguishable |
| scFoundation-ridge | frozen | 44 | 2.102 [1.496, 3.632] | indistinguishable |
| DeKegel-RF | frozen | 45 | 2.232 [1.473, 3.073] | indistinguishable |
| GEARS-fitness | frozen | 46 | 2.310 [1.561, 4.307] | indistinguishable |
| GenePert | frozen | 47 | 2.312 [1.376, 3.371] | indistinguishable |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Locked test, k = 50</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.135 over 9 of 31 units.

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| ADD | k-shot | 1 | 0.445 [0.227, 0.740] |  |
| Singles-ridge | k-shot | 1 | 0.445 [0.227, 0.741] | indistinguishable |
| MID | k-shot | 3 | 0.446 [0.227, 0.742] | indistinguishable |
| MIN | k-shot | 4 | 0.449 [0.227, 0.746] | indistinguishable |
| FS_LIN5_lam | k-shot | 5 | 0.450 [0.227, 0.747] | indistinguishable |
| UCE-33L-ridge | k-shot | 6 | 0.457 [0.227, 0.758] | indistinguishable |
| NG-MC | k-shot | 7 | 0.464 [0.230, 0.790] | indistinguishable |
| scFoundation-ridge | k-shot | 8 | 0.467 [0.227, 0.767] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 9 | 0.484 [0.228, 0.804] | indistinguishable |
| Opal-v1-API-K562 | k-shot | 10 | 0.493 [0.240, 0.793] | indistinguishable |
| GeneCompass-ridge | k-shot | 11 | 0.501 [0.229, 0.830] | indistinguishable |
| scGPT-human-ridge | k-shot | 12 | 0.509 [0.230, 0.847] | indistinguishable |
| scGPT-pancancer-ridge | k-shot | 13 | 0.511 [0.230, 0.859] | indistinguishable |
| scPRINT-ridge | k-shot | 14 | 0.551 [0.238, 0.913] | indistinguishable |
| ESM2-ridge | k-shot | 15 | 0.563 [0.242, 0.928] | indistinguishable |
| AE-Linear | k-shot | 16 | 0.564 [0.243, 0.961] | indistinguishable |
| scGPT-PCA-ridge | k-shot | 17 | 0.577 [0.246, 0.987] | indistinguishable |
| scBIG-module-ridge | k-shot | 18 | 0.581 [0.250, 1.006] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 19 | 0.588 [0.251, 1.011] | indistinguishable |
| GenePT-ridge | k-shot | 20 | 0.616 [0.255, 1.071] | indistinguishable |
| DeKegel-RF | k-shot | 21 | 0.793 [0.279, 1.523] | indistinguishable |
| GenePert | k-shot | 22 | 0.834 [0.293, 1.811] | indistinguishable |
| NetProp | k-shot | 23 | 0.998 [0.996, 0.999] | indistinguishable |
| MID | frozen | 24 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 24 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | frozen | 26 | 1.064 [1.000, 1.190] | indistinguishable |
| MIN | frozen | 27 | 1.123 [0.604, 2.143] | indistinguishable |
| GEARS-fitness | k-shot | 28 | 1.202 [0.392, 2.896] | indistinguishable |
| ADD | frozen | 29 | 1.281 [0.594, 2.282] | indistinguishable |
| NG-MC | frozen | 30 | 1.287 [0.601, 2.280] | indistinguishable |
| scGPT-PCA-ridge | frozen | 31 | 1.512 [1.021, 2.237] | indistinguishable |
| AE-Linear | frozen | 32 | 1.532 [1.019, 2.257] | indistinguishable |
| Geneformer-104M-ridge | frozen | 33 | 1.609 [1.129, 2.311] | indistinguishable |
| Singles-ridge | frozen | 34 | 1.675 [1.082, 2.450] | indistinguishable |
| scBIG-module-ridge | frozen | 35 | 1.813 [1.143, 2.741] | indistinguishable |
| ESM2-ridge | frozen | 36 | 1.973 [1.396, 3.339] | indistinguishable |
| GenePT-ridge | frozen | 37 | 1.998 [1.394, 3.393] | indistinguishable |
| scPRINT-ridge | frozen | 38 | 1.999 [1.430, 3.321] | indistinguishable |
| scGPT-pancancer-ridge | frozen | 39 | 2.003 [1.469, 3.273] | indistinguishable |
| scGPT-human-ridge | frozen | 40 | 2.033 [1.470, 3.383] | indistinguishable |
| Geneformer-v2-ridge | frozen | 41 | 2.064 [1.489, 3.483] | indistinguishable |
| GeneCompass-ridge | frozen | 42 | 2.094 [1.496, 3.608] | indistinguishable |
| UCE-33L-ridge | frozen | 43 | 2.096 [1.503, 3.585] | indistinguishable |
| scFoundation-ridge | frozen | 44 | 2.102 [1.496, 3.631] | indistinguishable |
| DeKegel-RF | frozen | 45 | 2.232 [1.473, 3.073] | indistinguishable |
| GEARS-fitness | frozen | 46 | 2.310 [1.561, 4.307] | indistinguishable |
| GenePert | frozen | 47 | 2.312 [1.376, 3.370] | indistinguishable |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Retrospective SHEN26, k = 0 (zero-shot)</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.258 over 2 of 2 units.

1 labs, 2 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| MID | 1 | 1.000 [1.000, 1.000] |  |
| NetProp | 1 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | 1 | 1.000 [1.000, 1.000] | indistinguishable |
| scPRINT-ridge | 4 | 1.017 [0.990, 1.045] | indistinguishable |
| scGPT-pancancer-ridge | 5 | 1.029 [0.997, 1.062] | indistinguishable |
| ESM2-ridge | 6 | 1.033 [0.995, 1.072] | indistinguishable |
| Geneformer-v2-ridge | 7 | 1.035 [0.998, 1.074] | indistinguishable |
| GeneCompass-ridge | 8 | 1.043 [1.013, 1.074] | indistinguishable |
| scGPT-human-ridge | 9 | 1.051 [1.029, 1.074] | indistinguishable |
| UCE-33L-ridge | 10 | 1.052 [1.012, 1.093] | indistinguishable |
| Singles-ridge | 10 | 1.052 [1.043, 1.062] | indistinguishable |
| scFoundation-ridge | 12 | 1.059 [1.024, 1.096] | indistinguishable |
| scBIG-module-ridge | 13 | 1.069 [1.051, 1.088] | indistinguishable |
| ADD | 14 | 1.104 [1.041, 1.169] | indistinguishable |
| NG-MC | 15 | 1.124 [1.059, 1.193] | indistinguishable |
| GEARS-fitness | 16 | 1.130 [1.116, 1.144] | indistinguishable |
| GenePT-ridge | 17 | 1.138 [1.123, 1.154] | indistinguishable |
| Geneformer-104M-ridge | 18 | 1.158 [1.065, 1.260] | indistinguishable |
| AE-Linear | 19 | 1.214 [1.125, 1.310] | indistinguishable |
| scGPT-PCA-ridge | 20 | 1.216 [1.110, 1.333] | indistinguishable |
| MIN | 21 | 1.296 [1.250, 1.344] | indistinguishable |
| DeKegel-RF | 22 | 1.410 [1.283, 1.549] | indistinguishable |
| GenePert | 23 | 1.579 [1.426, 1.748] | indistinguishable |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Retrospective SHEN26, k = 5</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.258 over 2 of 2 units.

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  |
| MID | frozen | 1 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 1 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | frozen | 1 | 1.000 [1.000, 1.000] | indistinguishable |
| scPRINT-ridge | frozen | 5 | 1.017 [0.990, 1.044] | indistinguishable |
| scGPT-pancancer-ridge | frozen | 6 | 1.029 [0.997, 1.062] | indistinguishable |
| ESM2-ridge | frozen | 7 | 1.033 [0.995, 1.072] | indistinguishable |
| Geneformer-v2-ridge | frozen | 8 | 1.035 [0.998, 1.074] | indistinguishable |
| GeneCompass-ridge | frozen | 9 | 1.043 [1.013, 1.074] | indistinguishable |
| scGPT-human-ridge | frozen | 10 | 1.051 [1.029, 1.074] | indistinguishable |
| UCE-33L-ridge | frozen | 10 | 1.051 [1.012, 1.093] | indistinguishable |
| Singles-ridge | frozen | 12 | 1.052 [1.043, 1.062] | indistinguishable |
| scFoundation-ridge | frozen | 13 | 1.059 [1.023, 1.096] | indistinguishable |
| scBIG-module-ridge | frozen | 14 | 1.070 [1.051, 1.089] | indistinguishable |
| ADD | frozen | 15 | 1.104 [1.041, 1.170] | indistinguishable |
| NG-MC | frozen | 16 | 1.124 [1.059, 1.194] | indistinguishable |
| GEARS-fitness | frozen | 17 | 1.129 [1.115, 1.144] | indistinguishable |
| GenePT-ridge | frozen | 18 | 1.139 [1.123, 1.154] | indistinguishable |
| Geneformer-104M-ridge | frozen | 19 | 1.158 [1.064, 1.260] | indistinguishable |
| AE-Linear | frozen | 20 | 1.214 [1.125, 1.311] | indistinguishable |
| scGPT-PCA-ridge | frozen | 21 | 1.216 [1.109, 1.333] | indistinguishable |
| MID | k-shot | 22 | 1.219 [1.125, 1.321] | indistinguishable |
| Opal-v1-API-K562 | k-shot | 22 | 1.219 [1.125, 1.321] | indistinguishable |
| MIN | k-shot | 24 | 1.236 [1.136, 1.344] | indistinguishable |
| ADD | k-shot | 25 | 1.244 [1.149, 1.347] | indistinguishable |
| Singles-ridge | k-shot | 26 | 1.251 [1.138, 1.375] | indistinguishable |
| scBIG-module-ridge | k-shot | 27 | 1.256 [1.164, 1.356] | indistinguishable |
| UCE-33L-ridge | k-shot | 28 | 1.267 [1.141, 1.407] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 28 | 1.267 [1.145, 1.403] | indistinguishable |
| NG-MC | k-shot | 30 | 1.270 [1.173, 1.375] | indistinguishable |
| scFoundation-ridge | k-shot | 31 | 1.271 [1.156, 1.397] | indistinguishable |
| FS_LIN5_lam | k-shot | 32 | 1.281 [1.137, 1.444] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 33 | 1.284 [1.198, 1.376] | indistinguishable |
| GeneCompass-ridge | k-shot | 34 | 1.285 [1.180, 1.399] | indistinguishable |
| scGPT-pancancer-ridge | k-shot | 35 | 1.292 [1.172, 1.423] | indistinguishable |
| MIN | frozen | 36 | 1.296 [1.251, 1.344] | indistinguishable |
| scGPT-human-ridge | k-shot | 37 | 1.309 [1.197, 1.431] | indistinguishable |
| DeKegel-RF | k-shot | 38 | 1.321 [1.252, 1.393] | indistinguishable |
| scGPT-PCA-ridge | k-shot | 39 | 1.328 [1.260, 1.400] | indistinguishable |
| scPRINT-ridge | k-shot | 40 | 1.329 [1.205, 1.466] | indistinguishable |
| ESM2-ridge | k-shot | 41 | 1.374 [1.241, 1.521] | indistinguishable |
| AE-Linear | k-shot | 42 | 1.385 [1.292, 1.485] | indistinguishable |
| DeKegel-RF | frozen | 43 | 1.410 [1.283, 1.550] | indistinguishable |
| GenePT-ridge | k-shot | 44 | 1.484 [1.365, 1.614] | indistinguishable |
| GenePert | frozen | 45 | 1.579 [1.425, 1.749] | indistinguishable |
| GEARS-fitness | k-shot | 46 | 1.588 [1.533, 1.646] | indistinguishable |
| GenePert | k-shot | 47 | 1.688 [1.564, 1.822] | indistinguishable |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Retrospective SHEN26, k = 10</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.258 over 2 of 2 units.

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  |
| MID | frozen | 1 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 1 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | frozen | 1 | 1.000 [1.000, 1.000] | indistinguishable |
| scPRINT-ridge | frozen | 5 | 1.016 [0.990, 1.044] | indistinguishable |
| scGPT-pancancer-ridge | frozen | 6 | 1.028 [0.997, 1.061] | indistinguishable |
| ESM2-ridge | frozen | 7 | 1.033 [0.996, 1.072] | indistinguishable |
| Geneformer-v2-ridge | frozen | 8 | 1.035 [0.998, 1.073] | indistinguishable |
| GeneCompass-ridge | frozen | 9 | 1.043 [1.013, 1.073] | indistinguishable |
| scGPT-human-ridge | frozen | 10 | 1.051 [1.029, 1.073] | indistinguishable |
| UCE-33L-ridge | frozen | 10 | 1.051 [1.012, 1.092] | indistinguishable |
| Singles-ridge | frozen | 12 | 1.052 [1.043, 1.062] | indistinguishable |
| scFoundation-ridge | frozen | 13 | 1.058 [1.023, 1.095] | indistinguishable |
| scBIG-module-ridge | frozen | 14 | 1.069 [1.050, 1.088] | indistinguishable |
| ADD | frozen | 15 | 1.104 [1.042, 1.169] | indistinguishable |
| NG-MC | frozen | 16 | 1.125 [1.060, 1.193] | indistinguishable |
| GEARS-fitness | frozen | 17 | 1.130 [1.115, 1.144] | indistinguishable |
| GenePT-ridge | frozen | 18 | 1.138 [1.123, 1.153] | indistinguishable |
| Geneformer-104M-ridge | frozen | 19 | 1.159 [1.065, 1.260] | indistinguishable |
| MID | k-shot | 20 | 1.167 [1.110, 1.226] | indistinguishable |
| Opal-v1-API-K562 | k-shot | 20 | 1.167 [1.110, 1.226] | indistinguishable |
| MIN | k-shot | 20 | 1.167 [1.107, 1.230] | indistinguishable |
| ADD | k-shot | 23 | 1.177 [1.122, 1.235] | indistinguishable |
| FS_LIN5_lam | k-shot | 24 | 1.190 [1.127, 1.257] | indistinguishable |
| Singles-ridge | k-shot | 25 | 1.191 [1.132, 1.252] | indistinguishable |
| UCE-33L-ridge | k-shot | 26 | 1.198 [1.134, 1.265] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 26 | 1.198 [1.138, 1.261] | indistinguishable |
| NG-MC | k-shot | 28 | 1.203 [1.150, 1.259] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 29 | 1.207 [1.168, 1.246] | indistinguishable |
| scBIG-module-ridge | k-shot | 29 | 1.207 [1.155, 1.262] | indistinguishable |
| GeneCompass-ridge | k-shot | 31 | 1.212 [1.161, 1.265] | indistinguishable |
| scFoundation-ridge | k-shot | 31 | 1.212 [1.148, 1.278] | indistinguishable |
| AE-Linear | frozen | 33 | 1.214 [1.126, 1.310] | indistinguishable |
| scGPT-PCA-ridge | frozen | 34 | 1.217 [1.110, 1.333] | indistinguishable |
| scGPT-pancancer-ridge | k-shot | 34 | 1.217 [1.162, 1.276] | indistinguishable |
| scGPT-human-ridge | k-shot | 36 | 1.234 [1.190, 1.278] | indistinguishable |
| scGPT-PCA-ridge | k-shot | 37 | 1.239 [1.186, 1.293] | indistinguishable |
| DeKegel-RF | k-shot | 38 | 1.241 [1.197, 1.288] | indistinguishable |
| scPRINT-ridge | k-shot | 39 | 1.247 [1.197, 1.299] | indistinguishable |
| ESM2-ridge | k-shot | 40 | 1.280 [1.209, 1.356] | indistinguishable |
| MIN | frozen | 41 | 1.296 [1.249, 1.345] | indistinguishable |
| AE-Linear | k-shot | 42 | 1.327 [1.280, 1.377] | indistinguishable |
| DeKegel-RF | frozen | 43 | 1.410 [1.284, 1.549] | indistinguishable |
| GenePT-ridge | k-shot | 44 | 1.426 [1.357, 1.498] | indistinguishable |
| GEARS-fitness | k-shot | 45 | 1.471 [1.451, 1.491] | indistinguishable |
| GenePert | k-shot | 46 | 1.522 [1.465, 1.581] | indistinguishable |
| GenePert | frozen | 47 | 1.579 [1.426, 1.749] | indistinguishable |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Retrospective SHEN26, k = 20</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.258 over 2 of 2 units.

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  |
| MID | frozen | 1 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 1 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | frozen | 1 | 1.000 [1.000, 1.000] | indistinguishable |
| scPRINT-ridge | frozen | 5 | 1.017 [0.989, 1.045] | indistinguishable |
| scGPT-pancancer-ridge | frozen | 6 | 1.028 [0.996, 1.062] | indistinguishable |
| ESM2-ridge | frozen | 7 | 1.033 [0.994, 1.073] | indistinguishable |
| Geneformer-v2-ridge | frozen | 8 | 1.035 [0.998, 1.074] | indistinguishable |
| GeneCompass-ridge | frozen | 9 | 1.043 [1.013, 1.075] | indistinguishable |
| scGPT-human-ridge | frozen | 10 | 1.051 [1.028, 1.075] | indistinguishable |
| UCE-33L-ridge | frozen | 10 | 1.051 [1.011, 1.093] | indistinguishable |
| Singles-ridge | frozen | 12 | 1.053 [1.044, 1.061] | indistinguishable |
| scFoundation-ridge | frozen | 13 | 1.059 [1.023, 1.097] | indistinguishable |
| scBIG-module-ridge | frozen | 14 | 1.070 [1.052, 1.088] | indistinguishable |
| MIN | k-shot | 15 | 1.101 [1.042, 1.164] | indistinguishable |
| MID | k-shot | 16 | 1.102 [1.043, 1.165] | indistinguishable |
| Opal-v1-API-K562 | k-shot | 16 | 1.102 [1.043, 1.165] | indistinguishable |
| ADD | frozen | 18 | 1.104 [1.042, 1.170] | indistinguishable |
| ADD | k-shot | 19 | 1.106 [1.047, 1.168] | indistinguishable |
| FS_LIN5_lam | k-shot | 20 | 1.109 [1.039, 1.184] | indistinguishable |
| Singles-ridge | k-shot | 21 | 1.110 [1.045, 1.179] | indistinguishable |
| UCE-33L-ridge | k-shot | 22 | 1.117 [1.052, 1.186] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 23 | 1.118 [1.054, 1.186] | indistinguishable |
| NG-MC | frozen | 24 | 1.125 [1.060, 1.194] | indistinguishable |
| GeneCompass-ridge | k-shot | 25 | 1.126 [1.062, 1.193] | indistinguishable |
| scFoundation-ridge | k-shot | 26 | 1.127 [1.062, 1.196] | indistinguishable |
| scBIG-module-ridge | k-shot | 27 | 1.130 [1.074, 1.189] | indistinguishable |
| GEARS-fitness | frozen | 27 | 1.130 [1.114, 1.147] | indistinguishable |
| GenePT-ridge | frozen | 29 | 1.138 [1.122, 1.155] | indistinguishable |
| NG-MC | k-shot | 30 | 1.140 [1.076, 1.207] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 31 | 1.142 [1.095, 1.192] | indistinguishable |
| scGPT-pancancer-ridge | k-shot | 32 | 1.145 [1.088, 1.204] | indistinguishable |
| scGPT-human-ridge | k-shot | 33 | 1.147 [1.098, 1.198] | indistinguishable |
| Geneformer-104M-ridge | frozen | 34 | 1.158 [1.065, 1.260] | indistinguishable |
| scPRINT-ridge | k-shot | 35 | 1.163 [1.115, 1.212] | indistinguishable |
| DeKegel-RF | k-shot | 36 | 1.172 [1.120, 1.227] | indistinguishable |
| scGPT-PCA-ridge | k-shot | 37 | 1.180 [1.136, 1.225] | indistinguishable |
| ESM2-ridge | k-shot | 38 | 1.201 [1.135, 1.271] | indistinguishable |
| AE-Linear | frozen | 39 | 1.215 [1.126, 1.311] | indistinguishable |
| scGPT-PCA-ridge | frozen | 40 | 1.216 [1.110, 1.332] | indistinguishable |
| AE-Linear | k-shot | 41 | 1.242 [1.207, 1.278] | indistinguishable |
| MIN | frozen | 42 | 1.296 [1.250, 1.344] | indistinguishable |
| GenePT-ridge | k-shot | 43 | 1.307 [1.262, 1.354] | indistinguishable |
| GEARS-fitness | k-shot | 44 | 1.343 [1.338, 1.347] | indistinguishable |
| DeKegel-RF | frozen | 45 | 1.412 [1.285, 1.551] | indistinguishable |
| GenePert | k-shot | 46 | 1.429 [1.402, 1.457] | indistinguishable |
| GenePert | frozen | 47 | 1.579 [1.426, 1.750] | indistinguishable |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

<details>
<summary>Retrospective SHEN26, k = 50</summary>

Noise ceiling (replicate MSE / MID, k = 0). 0.258 over 2 of 2 units.

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| MIN | k-shot | 1 | 0.966 [0.934, 0.998] |  |
| FS_LIN5_lam | k-shot | 1 | 0.966 [0.933, 0.999] | indistinguishable |
| MID | k-shot | 3 | 0.967 [0.936, 0.998] | indistinguishable |
| Opal-v1-API-K562 | k-shot | 3 | 0.967 [0.936, 0.998] | indistinguishable |
| Singles-ridge | k-shot | 5 | 0.968 [0.937, 0.999] | indistinguishable |
| ADD | k-shot | 5 | 0.968 [0.938, 0.999] | indistinguishable |
| UCE-33L-ridge | k-shot | 7 | 0.973 [0.939, 1.008] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 8 | 0.975 [0.939, 1.013] | indistinguishable |
| scFoundation-ridge | k-shot | 9 | 0.981 [0.952, 1.012] | indistinguishable |
| GeneCompass-ridge | k-shot | 10 | 0.982 [0.952, 1.013] | indistinguishable |
| scBIG-module-ridge | k-shot | 11 | 0.986 [0.955, 1.017] | indistinguishable |
| NG-MC | k-shot | 12 | 0.993 [0.958, 1.029] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 13 | 0.996 [0.975, 1.019] | indistinguishable |
| scGPT-pancancer-ridge | k-shot | 14 | 0.997 [0.967, 1.027] | indistinguishable |
| NetProp | k-shot | 15 | 0.999 [0.999, 1.000] | indistinguishable |
| MID | frozen | 16 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 16 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | frozen | 16 | 1.000 [1.000, 1.000] | indistinguishable |
| scGPT-human-ridge | k-shot | 19 | 1.003 [0.979, 1.027] | indistinguishable |
| scPRINT-ridge | k-shot | 20 | 1.016 [0.992, 1.041] | indistinguishable |
| scPRINT-ridge | frozen | 21 | 1.017 [0.990, 1.045] | indistinguishable |
| scGPT-pancancer-ridge | frozen | 22 | 1.028 [0.997, 1.061] | indistinguishable |
| scGPT-PCA-ridge | k-shot | 23 | 1.032 [1.011, 1.054] | indistinguishable |
| ESM2-ridge | frozen | 24 | 1.033 [0.995, 1.072] | indistinguishable |
| DeKegel-RF | k-shot | 25 | 1.035 [1.015, 1.055] | indistinguishable |
| Geneformer-v2-ridge | frozen | 26 | 1.036 [0.999, 1.074] | indistinguishable |
| GeneCompass-ridge | frozen | 27 | 1.044 [1.014, 1.074] | indistinguishable |
| ESM2-ridge | k-shot | 28 | 1.051 [1.012, 1.092] | indistinguishable |
| scGPT-human-ridge | frozen | 29 | 1.052 [1.029, 1.074] | indistinguishable |
| UCE-33L-ridge | frozen | 29 | 1.052 [1.013, 1.092] | indistinguishable |
| Singles-ridge | frozen | 29 | 1.052 [1.045, 1.060] | indistinguishable |
| scFoundation-ridge | frozen | 32 | 1.059 [1.025, 1.095] | indistinguishable |
| scBIG-module-ridge | frozen | 33 | 1.069 [1.051, 1.086] | indistinguishable |
| AE-Linear | k-shot | 34 | 1.090 [1.076, 1.103] | indistinguishable |
| ADD | frozen | 35 | 1.103 [1.042, 1.168] | indistinguishable |
| NG-MC | frozen | 36 | 1.123 [1.060, 1.190] | indistinguishable |
| GEARS-fitness | frozen | 37 | 1.133 [1.119, 1.147] | indistinguishable |
| GenePT-ridge | frozen | 38 | 1.137 [1.122, 1.153] | indistinguishable |
| GenePT-ridge | k-shot | 39 | 1.149 [1.118, 1.181] | indistinguishable |
| Geneformer-104M-ridge | frozen | 40 | 1.158 [1.066, 1.257] | indistinguishable |
| GEARS-fitness | k-shot | 41 | 1.212 [1.205, 1.218] | indistinguishable |
| AE-Linear | frozen | 42 | 1.213 [1.125, 1.308] | indistinguishable |
| scGPT-PCA-ridge | frozen | 43 | 1.216 [1.112, 1.330] | indistinguishable |
| GenePert | k-shot | 44 | 1.252 [1.252, 1.253] | indistinguishable |
| MIN | frozen | 45 | 1.297 [1.251, 1.344] | indistinguishable |
| DeKegel-RF | frozen | 46 | 1.408 [1.285, 1.542] | indistinguishable |
| GenePert | frozen | 47 | 1.579 [1.428, 1.746] | indistinguishable |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

</details>

## Restricted-licence labs

These tables report per-lab scores for the registered methods. Each cell shows MSE / MID and its within-lab rank. Raw inputs and rebuilt labels stay outside the checkout. The public checkout reproduces these scores from aggregate error summaries and checksummed receipts.

DU17 is part of registered development. HAN17, KLINGBEIL24 and SCHEMATIC25 are part of the registered locked test. ABBVIE25 was excluded from the 17-lab round because its original integer construct counts could not be verified. The supplemental ABBVIE25 evaluation uses the published-abundance candidate as an exploratory holdout. PARPI25 is pending a verified source and licence. [Supplemental registration](supplemental-registration.json)

### DU17 (restricted licence)

Noise ceiling (replicate MSE / MID, k = 0). 2.236 over 1 of 1 units.

| Method | Variant | k = 0 | k = 5 | k = 10 | k = 20 | k = 50 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| ADD | frozen | 2.441 (#17) | 2.441 (#41) | 2.441 (#41) | 2.441 (#41) | 2.441 (#41) |
| ADD | k-shot | — | 0.770 (#11) | 0.577 (#7) | 0.546 (#7) | 0.483 (#2) |
| AE-Linear | frozen | 2.906 (#23) | 2.907 (#47) | 2.906 (#47) | 2.907 (#47) | 2.907 (#47) |
| AE-Linear | k-shot | — | 0.818 (#18) | 0.624 (#20) | 0.567 (#18) | 0.502 (#18) |
| DeKegel-RF | frozen | 2.706 (#21) | 2.706 (#45) | 2.705 (#45) | 2.706 (#45) | 2.706 (#45) |
| DeKegel-RF | k-shot | — | 1.249 (#29) | 0.983 (#24) | 0.932 (#23) | 0.792 (#23) |
| ESM2-ridge | frozen | 2.179 (#14) | 2.179 (#38) | 2.179 (#38) | 2.179 (#38) | 2.179 (#38) |
| ESM2-ridge | k-shot | — | 0.790 (#14) | 0.600 (#17) | 0.566 (#17) | 0.506 (#20) |
| FS_LIN5_lam | k-shot | — | 0.743 (#6) | 0.575 (#5) | 0.540 (#2) | 0.482 (#1) |
| GEARS-fitness | frozen | 1.197 (#5) | 1.197 (#28) | 1.197 (#29) | 1.197 (#29) | 1.197 (#29) |
| GEARS-fitness | k-shot | — | 1.125 (#27) | 0.941 (#23) | 0.932 (#23) | 0.799 (#24) |
| GeneCompass-ridge | frozen | 2.111 (#10) | 2.111 (#34) | 2.111 (#34) | 2.111 (#34) | 2.111 (#34) |
| GeneCompass-ridge | k-shot | — | 0.725 (#2) | 0.578 (#9) | 0.546 (#7) | 0.486 (#7) |
| GenePT-ridge | frozen | 2.253 (#16) | 2.253 (#40) | 2.253 (#40) | 2.252 (#40) | 2.253 (#40) |
| GenePT-ridge | k-shot | — | 0.783 (#12) | 0.586 (#15) | 0.556 (#16) | 0.501 (#17) |
| GenePert | frozen | 2.521 (#19) | 2.521 (#43) | 2.521 (#43) | 2.521 (#43) | 2.521 (#43) |
| GenePert | k-shot | — | 0.868 (#21) | 0.658 (#22) | 0.594 (#21) | 0.530 (#21) |
| Geneformer-104M-ridge | frozen | 2.637 (#20) | 2.637 (#44) | 2.636 (#44) | 2.637 (#44) | 2.637 (#44) |
| Geneformer-104M-ridge | k-shot | — | 0.810 (#16) | 0.600 (#17) | 0.555 (#14) | 0.497 (#16) |
| Geneformer-v2-ridge | frozen | 2.142 (#13) | 2.142 (#37) | 2.142 (#37) | 2.142 (#37) | 2.142 (#37) |
| Geneformer-v2-ridge | k-shot | — | 0.748 (#10) | 0.582 (#12) | 0.547 (#12) | 0.488 (#11) |
| MID | frozen | 1.000 (#2) | 1.000 (#24) | 1.000 (#26) | 1.000 (#26) | 1.000 (#26) |
| MID | k-shot | — | 0.786 (#13) | 0.575 (#5) | 0.546 (#7) | 0.483 (#2) |
| MIN | frozen | 0.485 (#1) | 0.485 (#1) | 0.485 (#1) | 0.485 (#1) | 0.485 (#6) |
| MIN | k-shot | — | 0.820 (#19) | 0.579 (#11) | 0.546 (#7) | 0.484 (#5) |
| NG-MC | frozen | 2.462 (#18) | 2.462 (#42) | 2.462 (#42) | 2.462 (#42) | 2.462 (#42) |
| NG-MC | k-shot | — | 0.816 (#17) | 0.585 (#13) | 0.546 (#7) | 0.486 (#7) |
| NetProp | frozen | 1.000 (#2) | 1.000 (#24) | 1.000 (#26) | 1.000 (#26) | 1.000 (#26) |
| NetProp | k-shot | — | 0.999 (#23) | 0.998 (#25) | 0.996 (#25) | 0.990 (#25) |
| Opal-v1-API-K562 | frozen | 1.027 (#4) | 1.027 (#26) | 1.027 (#28) | 1.027 (#28) | 1.027 (#28) |
| Opal-v1-API-K562 | k-shot | — | 0.949 (#22) | 0.623 (#19) | 0.628 (#22) | 0.532 (#22) |
| Singles-ridge | frozen | 1.448 (#6) | 1.448 (#30) | 1.448 (#30) | 1.447 (#30) | 1.448 (#30) |
| Singles-ridge | k-shot | — | 0.745 (#9) | 0.570 (#2) | 0.543 (#4) | 0.483 (#2) |
| UCE-33L-ridge | frozen | 2.117 (#12) | 2.117 (#36) | 2.117 (#36) | 2.117 (#36) | 2.117 (#36) |
| UCE-33L-ridge | k-shot | — | 0.729 (#3) | 0.574 (#4) | 0.543 (#4) | 0.487 (#9) |
| scBIG-module-ridge | frozen | 1.529 (#7) | 1.529 (#31) | 1.529 (#31) | 1.529 (#31) | 1.529 (#31) |
| scBIG-module-ridge | k-shot | — | 0.809 (#15) | 0.585 (#13) | 0.573 (#20) | 0.496 (#15) |
| scFoundation-ridge | frozen | 2.102 (#9) | 2.102 (#33) | 2.102 (#33) | 2.102 (#33) | 2.102 (#33) |
| scFoundation-ridge | k-shot | — | 0.733 (#5) | 0.571 (#3) | 0.542 (#3) | 0.487 (#9) |
| scGPT-PCA-ridge | frozen | 2.869 (#22) | 2.869 (#46) | 2.869 (#46) | 2.869 (#46) | 2.869 (#46) |
| scGPT-PCA-ridge | k-shot | — | 0.828 (#20) | 0.630 (#21) | 0.572 (#19) | 0.504 (#19) |
| scGPT-human-ridge | frozen | 2.111 (#10) | 2.111 (#34) | 2.111 (#34) | 2.111 (#34) | 2.111 (#34) |
| scGPT-human-ridge | k-shot | — | 0.743 (#6) | 0.578 (#9) | 0.553 (#13) | 0.488 (#11) |
| scGPT-pancancer-ridge | frozen | 2.099 (#8) | 2.099 (#32) | 2.099 (#32) | 2.099 (#32) | 2.099 (#32) |
| scGPT-pancancer-ridge | k-shot | — | 0.732 (#4) | 0.577 (#7) | 0.545 (#6) | 0.488 (#11) |
| scPRINT-ridge | frozen | 2.195 (#15) | 2.195 (#39) | 2.195 (#39) | 2.195 (#39) | 2.195 (#39) |
| scPRINT-ridge | k-shot | — | 0.744 (#8) | 0.586 (#15) | 0.555 (#14) | 0.491 (#14) |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

### HAN17 (restricted licence)

Noise ceiling (replicate MSE / MID). No matched replicate units.

| Method | Variant | k = 0 | k = 5 | k = 10 | k = 20 | k = 50 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| ADD | frozen | 0.424 (#1) | 0.424 (#1) | 0.424 (#1) | 0.424 (#1) | 0.424 (#1) |
| ADD | k-shot | — | 0.635 (#3) | 0.543 (#3) | 0.532 (#4) | 0.450 (#3) |
| AE-Linear | frozen | 0.843 (#3) | 0.843 (#6) | 0.843 (#13) | 0.843 (#16) | 0.843 (#17) |
| AE-Linear | k-shot | — | 1.283 (#20) | 1.069 (#24) | 1.039 (#24) | 0.881 (#20) |
| DeKegel-RF | frozen | 2.383 (#9) | 2.383 (#31) | 2.383 (#31) | 2.383 (#31) | 2.382 (#32) |
| DeKegel-RF | k-shot | — | 1.942 (#30) | 1.993 (#30) | 1.647 (#30) | 1.506 (#30) |
| ESM2-ridge | frozen | 4.314 (#15) | 4.314 (#38) | 4.314 (#38) | 4.314 (#39) | 4.313 (#39) |
| ESM2-ridge | k-shot | — | 1.479 (#24) | 1.055 (#22) | 0.995 (#20) | 0.880 (#19) |
| FS_LIN5_lam | k-shot | — | 1.667 (#28) | 0.915 (#17) | 0.550 (#7) | 0.468 (#8) |
| GEARS-fitness | frozen | 6.000 (#23) | 6.000 (#47) | 6.000 (#47) | 6.000 (#47) | 5.997 (#47) |
| GEARS-fitness | k-shot | — | 5.534 (#46) | 5.192 (#46) | 4.309 (#38) | 3.598 (#36) |
| GeneCompass-ridge | frozen | 4.715 (#21) | 4.715 (#44) | 4.715 (#44) | 4.715 (#45) | 4.713 (#45) |
| GeneCompass-ridge | k-shot | — | 1.388 (#22) | 0.857 (#15) | 0.727 (#14) | 0.640 (#13) |
| GenePT-ridge | frozen | 4.325 (#17) | 4.325 (#40) | 4.325 (#40) | 4.325 (#41) | 4.324 (#41) |
| GenePT-ridge | k-shot | — | 1.744 (#29) | 1.374 (#29) | 1.256 (#28) | 1.054 (#28) |
| GenePert | frozen | 3.662 (#13) | 3.662 (#36) | 3.662 (#36) | 3.662 (#36) | 3.661 (#37) |
| GenePert | k-shot | — | 2.950 (#34) | 2.623 (#32) | 2.602 (#32) | 2.009 (#31) |
| Geneformer-104M-ridge | frozen | 0.983 (#5) | 0.983 (#10) | 0.983 (#18) | 0.983 (#19) | 0.982 (#23) |
| Geneformer-104M-ridge | k-shot | — | 1.504 (#25) | 1.222 (#26) | 1.219 (#27) | 1.033 (#27) |
| Geneformer-v2-ridge | frozen | 4.514 (#19) | 4.514 (#42) | 4.514 (#42) | 4.514 (#43) | 4.512 (#43) |
| Geneformer-v2-ridge | k-shot | — | 1.086 (#16) | 0.723 (#9) | 0.641 (#11) | 0.585 (#11) |
| MID | frozen | 1.000 (#6) | 1.000 (#12) | 1.000 (#19) | 1.000 (#21) | 1.000 (#25) |
| MID | k-shot | — | 0.787 (#5) | 0.569 (#5) | 0.537 (#6) | 0.454 (#5) |
| MIN | frozen | 2.830 (#11) | 2.830 (#33) | 2.830 (#34) | 2.830 (#34) | 2.829 (#34) |
| MIN | k-shot | — | 1.326 (#21) | 0.755 (#11) | 0.598 (#9) | 0.465 (#6) |
| NG-MC | frozen | 0.430 (#2) | 0.430 (#2) | 0.430 (#2) | 0.430 (#2) | 0.430 (#2) |
| NG-MC | k-shot | — | 0.646 (#4) | 0.554 (#4) | 0.536 (#5) | 0.465 (#6) |
| NetProp | frozen | 1.000 (#6) | 1.000 (#12) | 1.000 (#19) | 1.000 (#21) | 1.000 (#25) |
| NetProp | k-shot | — | 1.000 (#12) | 1.000 (#19) | 1.000 (#21) | 0.999 (#24) |
| Opal-v1-API-K562 | frozen | 1.261 (#8) | 1.261 (#19) | 1.261 (#27) | 1.261 (#29) | 1.262 (#29) |
| Opal-v1-API-K562 | k-shot | — | 1.008 (#15) | 0.748 (#10) | 0.690 (#12) | 0.619 (#12) |
| Singles-ridge | frozen | 2.725 (#10) | 2.725 (#32) | 2.726 (#33) | 2.725 (#33) | 2.725 (#33) |
| Singles-ridge | k-shot | — | 0.898 (#8) | 0.577 (#6) | 0.518 (#3) | 0.452 (#4) |
| UCE-33L-ridge | frozen | 4.651 (#20) | 4.651 (#43) | 4.651 (#43) | 4.651 (#44) | 4.650 (#44) |
| UCE-33L-ridge | k-shot | — | 0.981 (#9) | 0.629 (#7) | 0.562 (#8) | 0.486 (#9) |
| scBIG-module-ridge | frozen | 3.168 (#12) | 3.168 (#35) | 3.169 (#35) | 3.168 (#35) | 3.167 (#35) |
| scBIG-module-ridge | k-shot | — | 1.588 (#27) | 1.281 (#28) | 1.136 (#26) | 0.975 (#22) |
| scFoundation-ridge | frozen | 4.736 (#22) | 4.737 (#45) | 4.737 (#45) | 4.736 (#46) | 4.735 (#46) |
| scFoundation-ridge | k-shot | — | 0.992 (#11) | 0.663 (#8) | 0.598 (#9) | 0.527 (#10) |
| scGPT-PCA-ridge | frozen | 0.845 (#4) | 0.845 (#7) | 0.845 (#14) | 0.845 (#17) | 0.845 (#18) |
| scGPT-PCA-ridge | k-shot | — | 1.476 (#23) | 1.132 (#25) | 1.083 (#25) | 0.927 (#21) |
| scGPT-human-ridge | frozen | 4.386 (#18) | 4.386 (#41) | 4.386 (#41) | 4.386 (#42) | 4.384 (#42) |
| scGPT-human-ridge | k-shot | — | 1.177 (#18) | 0.872 (#16) | 0.724 (#13) | 0.671 (#15) |
| scGPT-pancancer-ridge | frozen | 4.213 (#14) | 4.213 (#37) | 4.214 (#37) | 4.213 (#37) | 4.212 (#38) |
| scGPT-pancancer-ridge | k-shot | — | 1.165 (#17) | 0.788 (#12) | 0.800 (#15) | 0.669 (#14) |
| scPRINT-ridge | frozen | 4.319 (#16) | 4.319 (#39) | 4.319 (#39) | 4.319 (#40) | 4.318 (#40) |
| scPRINT-ridge | k-shot | — | 1.542 (#26) | 1.061 (#23) | 0.871 (#18) | 0.813 (#16) |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

### KLINGBEIL24 (restricted licence)

Noise ceiling (replicate MSE / MID, k = 0). 0.136 over 1 of 22 units.

| Method | Variant | k = 0 | k = 5 | k = 10 | k = 20 | k = 50 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| ADD | frozen | 1.450 (#16) | 1.450 (#37) | 1.450 (#38) | 1.450 (#39) | 1.450 (#39) |
| ADD | k-shot | — | 0.966 (#6) | 0.849 (#4) | 0.739 (#4) | 0.647 (#2) |
| AE-Linear | frozen | 1.375 (#13) | 1.375 (#34) | 1.375 (#35) | 1.375 (#36) | 1.376 (#36) |
| AE-Linear | k-shot | — | 1.085 (#17) | 0.945 (#16) | 0.815 (#14) | 0.712 (#14) |
| DeKegel-RF | frozen | 1.228 (#8) | 1.228 (#28) | 1.228 (#29) | 1.229 (#30) | 1.229 (#31) |
| DeKegel-RF | k-shot | — | 1.665 (#46) | 1.471 (#39) | 1.244 (#31) | 1.095 (#29) |
| ESM2-ridge | frozen | 1.343 (#12) | 1.343 (#33) | 1.343 (#34) | 1.343 (#35) | 1.343 (#35) |
| ESM2-ridge | k-shot | — | 1.197 (#27) | 1.025 (#26) | 0.853 (#19) | 0.753 (#19) |
| FS_LIN5_lam | k-shot | — | 1.191 (#26) | 0.897 (#8) | 0.741 (#5) | 0.648 (#3) |
| GEARS-fitness | frozen | 1.599 (#21) | 1.599 (#43) | 1.599 (#44) | 1.599 (#44) | 1.600 (#45) |
| GEARS-fitness | k-shot | — | 2.380 (#47) | 2.099 (#47) | 1.765 (#47) | 1.589 (#44) |
| GeneCompass-ridge | frozen | 1.576 (#20) | 1.577 (#42) | 1.577 (#43) | 1.576 (#43) | 1.577 (#43) |
| GeneCompass-ridge | k-shot | — | 1.103 (#18) | 0.920 (#13) | 0.774 (#10) | 0.679 (#10) |
| GenePT-ridge | frozen | 1.302 (#9) | 1.302 (#29) | 1.302 (#31) | 1.301 (#32) | 1.302 (#32) |
| GenePT-ridge | k-shot | — | 1.311 (#31) | 1.092 (#27) | 0.914 (#21) | 0.799 (#20) |
| GenePert | frozen | 1.103 (#7) | 1.103 (#18) | 1.103 (#28) | 1.103 (#29) | 1.103 (#30) |
| GenePert | k-shot | — | 1.486 (#39) | 1.272 (#30) | 1.092 (#28) | 0.958 (#23) |
| Geneformer-104M-ridge | frozen | 1.312 (#11) | 1.312 (#32) | 1.312 (#33) | 1.312 (#34) | 1.312 (#34) |
| Geneformer-104M-ridge | k-shot | — | 1.141 (#23) | 0.986 (#20) | 0.847 (#18) | 0.746 (#18) |
| Geneformer-v2-ridge | frozen | 1.561 (#19) | 1.562 (#41) | 1.562 (#42) | 1.561 (#42) | 1.562 (#42) |
| Geneformer-v2-ridge | k-shot | — | 1.068 (#16) | 0.904 (#10) | 0.764 (#9) | 0.664 (#9) |
| MID | frozen | 1.000 (#4) | 1.000 (#8) | 1.000 (#23) | 1.000 (#25) | 1.000 (#26) |
| MID | k-shot | — | 0.931 (#3) | 0.834 (#1) | 0.735 (#1) | 0.648 (#3) |
| MIN | frozen | 0.899 (#1) | 0.899 (#1) | 0.899 (#9) | 0.899 (#20) | 0.899 (#21) |
| MIN | k-shot | — | 0.988 (#7) | 0.847 (#3) | 0.736 (#3) | 0.649 (#6) |
| NG-MC | frozen | 1.447 (#15) | 1.447 (#36) | 1.447 (#37) | 1.447 (#38) | 1.447 (#38) |
| NG-MC | k-shot | — | 1.001 (#12) | 0.915 (#12) | 0.795 (#13) | 0.695 (#13) |
| NetProp | frozen | 1.000 (#4) | 1.000 (#8) | 1.000 (#23) | 1.000 (#25) | 1.000 (#26) |
| NetProp | k-shot | — | 1.000 (#8) | 0.999 (#22) | 0.998 (#24) | 0.996 (#25) |
| Opal-v1-API-K562 | frozen | 1.000 (#4) | 1.000 (#8) | 1.000 (#23) | 1.000 (#25) | 1.000 (#26) |
| Opal-v1-API-K562 | k-shot | — | 0.931 (#3) | 0.834 (#1) | 0.735 (#1) | 0.648 (#3) |
| Singles-ridge | frozen | 0.914 (#2) | 0.914 (#2) | 0.914 (#11) | 0.914 (#21) | 0.914 (#22) |
| Singles-ridge | k-shot | — | 1.026 (#13) | 0.871 (#5) | 0.742 (#6) | 0.646 (#1) |
| UCE-33L-ridge | frozen | 1.605 (#22) | 1.606 (#44) | 1.606 (#45) | 1.605 (#45) | 1.606 (#46) |
| UCE-33L-ridge | k-shot | — | 1.053 (#14) | 0.886 (#6) | 0.752 (#8) | 0.655 (#7) |
| scBIG-module-ridge | frozen | 0.964 (#3) | 0.964 (#5) | 0.964 (#17) | 0.964 (#23) | 0.964 (#24) |
| scBIG-module-ridge | k-shot | — | 1.142 (#24) | 0.970 (#18) | 0.820 (#15) | 0.713 (#15) |
| scFoundation-ridge | frozen | 1.606 (#23) | 1.607 (#45) | 1.607 (#46) | 1.606 (#46) | 1.607 (#47) |
| scFoundation-ridge | k-shot | — | 1.062 (#15) | 0.895 (#7) | 0.751 (#7) | 0.657 (#8) |
| scGPT-PCA-ridge | frozen | 1.302 (#9) | 1.302 (#29) | 1.302 (#31) | 1.302 (#33) | 1.302 (#32) |
| scGPT-PCA-ridge | k-shot | — | 1.107 (#22) | 0.977 (#19) | 0.838 (#16) | 0.735 (#16) |
| scGPT-human-ridge | frozen | 1.514 (#18) | 1.514 (#40) | 1.514 (#41) | 1.514 (#41) | 1.514 (#41) |
| scGPT-human-ridge | k-shot | — | 1.103 (#18) | 0.933 (#15) | 0.790 (#12) | 0.686 (#12) |
| scGPT-pancancer-ridge | frozen | 1.473 (#17) | 1.473 (#38) | 1.473 (#40) | 1.473 (#40) | 1.473 (#40) |
| scGPT-pancancer-ridge | k-shot | — | 1.106 (#21) | 0.930 (#14) | 0.781 (#11) | 0.683 (#11) |
| scPRINT-ridge | frozen | 1.417 (#14) | 1.417 (#35) | 1.417 (#36) | 1.417 (#37) | 1.417 (#37) |
| scPRINT-ridge | k-shot | — | 1.190 (#25) | 0.997 (#21) | 0.839 (#17) | 0.738 (#17) |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

### SCHEMATIC25 (restricted licence)

Noise ceiling (replicate MSE / MID, k = 0). 0.321 over 7 of 7 units.

| Method | Variant | k = 0 | k = 5 | k = 10 | k = 20 | k = 50 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| ADD | frozen | 1.635 (#14) | 1.635 (#34) | 1.635 (#35) | 1.635 (#35) | 1.635 (#38) |
| ADD | k-shot | — | 1.312 (#6) | 1.089 (#5) | 0.955 (#1) | 0.847 (#1) |
| AE-Linear | frozen | 1.787 (#18) | 1.787 (#39) | 1.787 (#39) | 1.787 (#42) | 1.787 (#42) |
| AE-Linear | k-shot | — | 1.605 (#31) | 1.317 (#22) | 1.142 (#22) | 1.017 (#21) |
| DeKegel-RF | frozen | 3.252 (#23) | 3.252 (#47) | 3.252 (#47) | 3.252 (#47) | 3.252 (#47) |
| DeKegel-RF | k-shot | — | 2.257 (#43) | 1.932 (#41) | 1.670 (#37) | 1.504 (#33) |
| ESM2-ridge | frozen | 1.506 (#12) | 1.506 (#27) | 1.506 (#33) | 1.506 (#33) | 1.506 (#34) |
| ESM2-ridge | k-shot | — | 1.525 (#29) | 1.235 (#18) | 1.085 (#18) | 0.961 (#14) |
| FS_LIN5_lam | k-shot | — | 1.431 (#16) | 1.140 (#11) | 0.976 (#8) | 0.854 (#5) |
| GEARS-fitness | frozen | 1.871 (#19) | 1.871 (#40) | 1.871 (#40) | 1.871 (#43) | 1.871 (#43) |
| GEARS-fitness | k-shot | — | 2.283 (#44) | 2.067 (#45) | 1.735 (#38) | 1.572 (#35) |
| GeneCompass-ridge | frozen | 1.473 (#8) | 1.473 (#23) | 1.473 (#29) | 1.474 (#29) | 1.474 (#29) |
| GeneCompass-ridge | k-shot | — | 1.411 (#13) | 1.170 (#15) | 1.026 (#15) | 0.910 (#11) |
| GenePT-ridge | frozen | 1.607 (#13) | 1.607 (#33) | 1.607 (#34) | 1.607 (#34) | 1.607 (#37) |
| GenePT-ridge | k-shot | — | 1.709 (#36) | 1.375 (#24) | 1.202 (#24) | 1.079 (#24) |
| GenePert | frozen | 2.693 (#22) | 2.693 (#46) | 2.693 (#46) | 2.693 (#46) | 2.693 (#46) |
| GenePert | k-shot | — | 2.489 (#45) | 1.971 (#43) | 1.751 (#39) | 1.580 (#36) |
| Geneformer-104M-ridge | frozen | 1.954 (#20) | 1.954 (#41) | 1.954 (#42) | 1.954 (#44) | 1.954 (#44) |
| Geneformer-104M-ridge | k-shot | — | 1.466 (#20) | 1.246 (#20) | 1.095 (#20) | 0.974 (#16) |
| Geneformer-v2-ridge | frozen | 1.471 (#7) | 1.471 (#22) | 1.471 (#28) | 1.471 (#28) | 1.471 (#28) |
| Geneformer-v2-ridge | k-shot | — | 1.395 (#11) | 1.161 (#13) | 1.003 (#12) | 0.891 (#9) |
| MID | frozen | 1.000 (#1) | 1.000 (#1) | 1.000 (#1) | 1.000 (#9) | 1.000 (#18) |
| MID | k-shot | — | 1.306 (#5) | 1.105 (#7) | 0.962 (#3) | 0.849 (#3) |
| MIN | frozen | 1.445 (#4) | 1.445 (#17) | 1.445 (#25) | 1.445 (#25) | 1.445 (#25) |
| MIN | k-shot | — | 1.420 (#14) | 1.144 (#12) | 0.972 (#5) | 0.852 (#4) |
| NG-MC | frozen | 1.649 (#15) | 1.649 (#35) | 1.649 (#36) | 1.649 (#36) | 1.649 (#39) |
| NG-MC | k-shot | — | 1.404 (#12) | 1.162 (#14) | 1.019 (#14) | 0.906 (#10) |
| NetProp | frozen | 1.000 (#1) | 1.000 (#1) | 1.000 (#1) | 1.000 (#9) | 1.000 (#18) |
| NetProp | k-shot | — | 1.000 (#1) | 1.000 (#1) | 1.000 (#9) | 0.999 (#17) |
| Opal-v1-API-K562 | frozen | 1.014 (#3) | 1.014 (#4) | 1.014 (#4) | 1.014 (#13) | 1.014 (#20) |
| Opal-v1-API-K562 | k-shot | — | 1.318 (#7) | 1.121 (#10) | 0.974 (#6) | 0.866 (#7) |
| Singles-ridge | frozen | 1.774 (#16) | 1.774 (#37) | 1.774 (#37) | 1.774 (#40) | 1.774 (#40) |
| Singles-ridge | k-shot | — | 1.331 (#8) | 1.095 (#6) | 0.958 (#2) | 0.848 (#2) |
| UCE-33L-ridge | frozen | 1.475 (#9) | 1.475 (#24) | 1.475 (#30) | 1.475 (#30) | 1.475 (#30) |
| UCE-33L-ridge | k-shot | — | 1.351 (#9) | 1.119 (#9) | 0.975 (#7) | 0.866 (#7) |
| scBIG-module-ridge | frozen | 1.995 (#21) | 1.995 (#42) | 1.995 (#44) | 1.995 (#45) | 1.995 (#45) |
| scBIG-module-ridge | k-shot | — | 1.606 (#32) | 1.325 (#23) | 1.134 (#21) | 1.028 (#22) |
| scFoundation-ridge | frozen | 1.463 (#5) | 1.463 (#18) | 1.463 (#26) | 1.463 (#26) | 1.463 (#26) |
| scFoundation-ridge | k-shot | — | 1.371 (#10) | 1.114 (#8) | 0.968 (#4) | 0.862 (#6) |
| scGPT-PCA-ridge | frozen | 1.780 (#17) | 1.780 (#38) | 1.780 (#38) | 1.780 (#41) | 1.780 (#41) |
| scGPT-PCA-ridge | k-shot | — | 1.530 (#30) | 1.306 (#21) | 1.161 (#23) | 1.030 (#23) |
| scGPT-human-ridge | frozen | 1.463 (#5) | 1.463 (#18) | 1.463 (#26) | 1.463 (#26) | 1.463 (#26) |
| scGPT-human-ridge | k-shot | — | 1.423 (#15) | 1.171 (#16) | 1.039 (#16) | 0.921 (#12) |
| scGPT-pancancer-ridge | frozen | 1.484 (#11) | 1.484 (#26) | 1.484 (#32) | 1.484 (#32) | 1.484 (#32) |
| scGPT-pancancer-ridge | k-shot | — | 1.466 (#20) | 1.206 (#17) | 1.058 (#17) | 0.939 (#13) |
| scPRINT-ridge | frozen | 1.481 (#10) | 1.481 (#25) | 1.481 (#31) | 1.481 (#31) | 1.481 (#31) |
| scPRINT-ridge | k-shot | — | 1.515 (#28) | 1.242 (#19) | 1.094 (#19) | 0.968 (#15) |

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

24 of 24 methods completed the supplement. The [supplemental receipts](supplemental-results.json) include attempt times and failures.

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

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

## Registered development footprint

Footprints use one CPU thread. The byte count covers the embedding or pretrained files used by the scorer. Training CPU time sums the development-fold fits. Inference timing includes target calibration. GenePert and Opal cache frozen predictions in the repeated-draw report.

| Model | Fitted + target params | Embedding MiB | Peak MiB | Train CPU s | CPU s / 1k | Hardware |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| ADD | 0 + 6 | 0.00 | 366.61 | 0.438 | 0.00006 | Intel Core i7-14700K |
| MIN | 0 + 6 | 0.00 | 366.22 | 0.391 | 0.00006 | Intel Core i7-14700K |
| MID | 0 + 6 | 0.00 | 366.69 | 0.406 | 0.00006 | Intel Core i7-14700K |
| FS_LIN5_lam | 0 + 6 | 0.00 | 366.36 | 0.391 | 0.00006 | Intel Core i7-14700K |
| AE-Linear | 99904 + 6 | 98.84 | 577.73 | 14.547 | 0.00063 | Intel Core i7-14700K |
| GenePert | 3072 + 6 | 98.84 | 2095.73 | 81.625 | 0.00057 | Intel Core i7-14700K |
| Geneformer-104M-ridge | 13088 + 6 | 54.43 | 502.62 | 6.578 | 0.00041 | Intel Core i7-14700K |
| scGPT-PCA-ridge | 8736 + 6 | 34.95 | 480.61 | 5.500 | 0.00041 | Intel Core i7-14700K |
| GEARS-fitness | 69449 + 6 | 0.00 | 701.56 | 162.938 | 0.00031 | Intel Core i7-14700K |
| NG-MC | 138128 + 6 | 0.00 | 429.84 | 91.766 | 0.00023 | Intel Core i7-14700K |
| DeKegel-RF | 19679 + 6 | 0.00 | 523.72 | 69.719 | 0.00344 | Intel Core i7-14700K |
| NetProp | 0 + 0 | 0.00 | 371.47 | 0.516 | 0.00175 | Intel Core i7-14700K |
| scBIG-module-ridge | 159 + 6 | 0.00 | 448.33 | 3.391 | 0.00021 | Intel Core i7-14700K |
| Singles-ridge | 6 + 6 | 0.00 | 367.93 | 1.328 | 0.00011 | Intel Core i7-14700K |
| GenePT-ridge | 39 + 6 | 3.74 | 467.87 | 3.500 | 0.00057 | Intel Core i7-14700K |
| ESM2-ridge | 39 + 6 | 1.18 | 441.97 | 2.938 | 0.00059 | Intel Core i7-14700K |
| Geneformer-v2-ridge | 39 + 6 | 81.55 | 444.98 | 3.688 | 0.00058 | Intel Core i7-14700K |
| scGPT-human-ridge | 39 + 6 | 34.88 | 444.13 | 3.234 | 0.00057 | Intel Core i7-14700K |
| scGPT-pancancer-ridge | 39 + 6 | 34.51 | 443.77 | 3.219 | 0.00057 | Intel Core i7-14700K |
| GeneCompass-ridge | 39 + 6 | 45.08 | 441.64 | 3.469 | 0.00057 | Intel Core i7-14700K |
| UCE-33L-ridge | 39 + 6 | 85.57 | 442.84 | 3.547 | 0.00060 | Intel Core i7-14700K |
| scFoundation-ridge | 39 + 6 | 51.72 | 442.60 | 3.250 | 0.00055 | Intel Core i7-14700K |
| scPRINT-ridge | 39 + 6 | 18.11 | 443.11 | 3.219 | 0.00057 | Intel Core i7-14700K |
| Opal-v1-API-K562 | 91809 + 6 | 0.63 | 565.88 | 1.969 | 0.00033 | Intel Core i7-14700K |

*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*

scBIG-module-ridge transfers a module representation into a scalar readout.

## Rank agreement across tracks

| Cohort | Track and k | Track and k | Common methods | Kendall τ-b |
| --- | --- | --- | ---: | ---: |
| registered | dev/0 | fresh/0 | 23 | 0.032 |
| registered | dev/0 | test/0 | 23 | 0.659 |
| registered | dev/5 | fresh/5 | 47 | -0.071 |
| registered | dev/5 | test/5 | 47 | 0.756 |
| registered | dev/10 | fresh/10 | 47 | -0.114 |
| registered | dev/10 | test/10 | 47 | 0.843 |
| registered | dev/20 | fresh/20 | 47 | 0.008 |
| registered | dev/20 | test/20 | 47 | 0.850 |
| registered | dev/50 | fresh/50 | 47 | 0.548 |
| registered | dev/50 | test/50 | 47 | 0.869 |
| registered | fresh/0 | test/0 | 23 | 0.167 |
| registered | fresh/5 | test/5 | 47 | -0.053 |
| registered | fresh/10 | test/10 | 47 | -0.105 |
| registered | fresh/20 | test/20 | 47 | -0.001 |
| registered | fresh/50 | test/50 | 47 | 0.550 |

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
