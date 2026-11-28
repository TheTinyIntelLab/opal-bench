# External model comparison

**Conflict of interest.** The Tiny Intelligence Lab developed Opal-Bench and Opal-v1-API-K562. The team had seen every public track before this round. Outside entrants may have had less access.

The shipped development pilot and the archived results use their historical inputs. Registered results require the rebuilt development cohort and a completed attempt receipt for each holdout.

The sole researcher completed the test holdout attempt under the retrospective protocol. Independent validation was unavailable.

The sole researcher completed the fresh holdout attempt under the retrospective protocol. Independent validation was unavailable.

The [machine-readable report](external-results.json) contains full-precision estimates, method input receipts and the Holm-adjusted p-value for every evaluated method pair.

On the pilot, `FS_LIN5_lam` is the original few-shot fit, and the k-shot MID row uses the common MID-anchored ridge correction.

Point ranks describe the score order. “Indistinguishable” means the Holm-adjusted paired lab test did not separate a method from the point leader. A singleton cohort has no sampling interval.

## Run status by model

The registered comparison uses 17 rebuilt development labs. ABBVIE25 was excluded because its original construct counts could not be verified. [Cohort amendment](../PREREG_EXTERNAL_AMENDMENT_11.md)

| Model | Shipped pilot | Clean development | Locked test | SHEN26 |
| --- | --- | --- | --- | --- |
| ADD | Scored | Scored | Scored | Scored |
| MIN | Scored | Scored | Scored | Scored |
| MID | Scored | Scored | Scored | Scored |
| FS_LIN5_lam | Scored | Scored | Scored | Scored |
| AE-Linear | Scored | Scored | Scored | Scored |
| GenePert | Scored | Scored | Scored | Scored |
| Geneformer-104M-ridge | Scored | Scored | Scored | Scored |
| scGPT-PCA-ridge | Scored | Scored | Scored | Scored |
| GEARS-fitness | Scored | Scored | Scored | Scored |
| NG-MC | Scored | Scored | Scored | Scored |
| DeKegel-RF | Scored | Scored | Scored | Scored |
| NetProp | Scored | Scored | Scored | Scored |
| scBIG-module-ridge | Scored | Scored | Scored | Scored |
| Singles-ridge | Scored | Scored | Scored | Scored |
| GenePT-ridge | Scored | Scored | Scored | Scored |
| ESM2-ridge | Scored | Scored | Scored | Scored |
| Geneformer-v2-ridge | Scored | Scored | Scored | Scored |
| scGPT-human-ridge | Scored | Scored | Scored | Scored |
| scGPT-pancancer-ridge | Scored | Scored | Scored | Scored |
| GeneCompass-ridge | Scored | Scored | Scored | Scored |
| UCE-33L-ridge | Scored | Scored | Scored | Scored |
| scFoundation-ridge | Scored | Scored | Scored | Scored |
| scPRINT-ridge | Scored | Scored | Scored | Scored |
| Opal-v1-API-K562 | Scored | Scored | Scored | Scored |

## External roster and development footprint

Footprints use one CPU thread. The published byte count covers the embedding or pretrained files used by the scorer. Training CPU time sums the development-fold fits. Inference timing includes target calibration.

GenePert and Opal-v1-API-K562 cache frozen predictions during the repeated-draw report. GenePert's uncached development-trial times are in the machine-readable report.

| Model | Status | Fitted + target params | Embedding MiB | Peak MiB | Train CPU s | CPU s / 1k | Hardware |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| ADD | Registered development | 0 + 6 | 0.00 | 366.61 | 0.438 | 0.00006 | Intel Core i7-14700K |
| MIN | Registered development | 0 + 6 | 0.00 | 366.22 | 0.391 | 0.00006 | Intel Core i7-14700K |
| MID | Registered development | 0 + 6 | 0.00 | 366.69 | 0.406 | 0.00006 | Intel Core i7-14700K |
| FS_LIN5_lam | Registered development | 0 + 6 | 0.00 | 366.36 | 0.391 | 0.00006 | Intel Core i7-14700K |
| AE-Linear | Registered development | 99904 + 6 | 98.84 | 577.73 | 14.547 | 0.00063 | Intel Core i7-14700K |
| GenePert | Registered development | 3072 + 6 | 98.84 | 2095.73 | 81.625 | 0.00057 | Intel Core i7-14700K |
| Geneformer-104M-ridge | Registered development | 13088 + 6 | 54.43 | 502.62 | 6.578 | 0.00041 | Intel Core i7-14700K |
| scGPT-PCA-ridge | Registered development | 8736 + 6 | 34.95 | 480.61 | 5.500 | 0.00041 | Intel Core i7-14700K |
| GEARS-fitness | Registered development | 69449 + 6 | 0.00 | 701.56 | 162.938 | 0.00031 | Intel Core i7-14700K |
| NG-MC | Registered development | 138128 + 6 | 0.00 | 429.84 | 91.766 | 0.00023 | Intel Core i7-14700K |
| DeKegel-RF | Registered development | 19679 + 6 | 0.00 | 523.72 | 69.719 | 0.00344 | Intel Core i7-14700K |
| NetProp | Registered development | 0 + 0 | 0.00 | 371.47 | 0.516 | 0.00175 | Intel Core i7-14700K |
| scBIG-module-ridge | Registered development | 159 + 6 | 0.00 | 448.33 | 3.391 | 0.00021 | Intel Core i7-14700K |
| Singles-ridge | Registered development | 6 + 6 | 0.00 | 367.93 | 1.328 | 0.00011 | Intel Core i7-14700K |
| GenePT-ridge | Registered development | 39 + 6 | 3.74 | 467.87 | 3.500 | 0.00057 | Intel Core i7-14700K |
| ESM2-ridge | Registered development | 39 + 6 | 1.18 | 441.97 | 2.938 | 0.00059 | Intel Core i7-14700K |
| Geneformer-v2-ridge | Registered development | 39 + 6 | 81.55 | 444.98 | 3.688 | 0.00058 | Intel Core i7-14700K |
| scGPT-human-ridge | Registered development | 39 + 6 | 34.88 | 444.13 | 3.234 | 0.00057 | Intel Core i7-14700K |
| scGPT-pancancer-ridge | Registered development | 39 + 6 | 34.51 | 443.77 | 3.219 | 0.00057 | Intel Core i7-14700K |
| GeneCompass-ridge | Registered development | 39 + 6 | 45.08 | 441.64 | 3.469 | 0.00057 | Intel Core i7-14700K |
| UCE-33L-ridge | Registered development | 39 + 6 | 85.57 | 442.84 | 3.547 | 0.00060 | Intel Core i7-14700K |
| scFoundation-ridge | Registered development | 39 + 6 | 51.72 | 442.60 | 3.250 | 0.00055 | Intel Core i7-14700K |
| scPRINT-ridge | Registered development | 39 + 6 | 18.11 | 443.11 | 3.219 | 0.00057 | Intel Core i7-14700K |
| Opal-v1-API-K562 | Registered development | 91809 + 6 | 0.63 | 565.88 | 1.969 | 0.00033 | Intel Core i7-14700K |

scBIG-module-ridge transfers the module representation into a scalar readout. See the model card for the adaptation.

## Registered development and holdout evaluation

### dev, k = 0 (zero-shot)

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
| GenePT-ridge | 22 | 2.139 [1.507, 3.155] | indistinguishable |
| DeKegel-RF | 23 | 2.347 [1.423, 3.824] | indistinguishable |

### dev, k = 5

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
| Geneformer-104M-ridge | k-shot | 18 | 1.027 [0.707, 1.406] | indistinguishable |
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
| GenePert | k-shot | 29 | 1.530 [1.158, 2.030] | indistinguishable |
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

### dev, k = 10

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
| NG-MC | k-shot | 13 | 0.838 [0.601, 1.107] | indistinguishable |
| scGPT-pancancer-ridge | k-shot | 14 | 0.838 [0.586, 1.117] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 15 | 0.849 [0.600, 1.134] | indistinguishable |
| scPRINT-ridge | k-shot | 16 | 0.893 [0.632, 1.188] | indistinguishable |
| AE-Linear | k-shot | 17 | 0.908 [0.676, 1.166] | indistinguishable |
| ESM2-ridge | k-shot | 18 | 0.922 [0.651, 1.230] | indistinguishable |
| scGPT-PCA-ridge | k-shot | 19 | 0.956 [0.727, 1.215] | indistinguishable |
| GenePT-ridge | k-shot | 20 | 0.977 [0.700, 1.299] | indistinguishable |
| NetProp | k-shot | 21 | 0.997 [0.994, 1.000] | indistinguishable |
| MID | frozen | 22 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 22 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | frozen | 24 | 1.011 [1.003, 1.022] | indistinguishable |
| MIN | frozen | 25 | 1.207 [0.929, 1.617] | indistinguishable |
| GenePert | k-shot | 26 | 1.256 [0.956, 1.660] | indistinguishable |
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

### dev, k = 20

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
| GeneCompass-ridge | k-shot | 11 | 0.627 [0.435, 0.839] | indistinguishable |
| scGPT-human-ridge | k-shot | 12 | 0.662 [0.465, 0.894] | indistinguishable |
| scGPT-pancancer-ridge | k-shot | 13 | 0.664 [0.459, 0.906] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 14 | 0.676 [0.478, 0.901] | indistinguishable |
| NG-MC | k-shot | 15 | 0.686 [0.493, 0.921] | indistinguishable |
| scPRINT-ridge | k-shot | 16 | 0.723 [0.504, 0.986] | indistinguishable |
| AE-Linear | k-shot | 17 | 0.728 [0.546, 0.939] | indistinguishable |
| ESM2-ridge | k-shot | 18 | 0.747 [0.519, 1.013] | indistinguishable |
| scGPT-PCA-ridge | k-shot | 19 | 0.760 [0.572, 0.978] | indistinguishable |
| GenePT-ridge | k-shot | 20 | 0.791 [0.560, 1.070] | indistinguishable |
| NetProp | k-shot | 21 | 0.995 [0.988, 0.999] | indistinguishable |
| MID | frozen | 22 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 22 | 1.000 [1.000, 1.000] | indistinguishable |
| GenePert | k-shot | 24 | 1.010 [0.747, 1.359] | indistinguishable |
| Opal-v1-API-K562 | frozen | 25 | 1.011 [1.003, 1.022] | indistinguishable |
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
| scFoundation-ridge | frozen | 36 | 1.820 [1.354, 2.509] | indistinguishable |
| GeneCompass-ridge | frozen | 37 | 1.830 [1.355, 2.554] | indistinguishable |
| UCE-33L-ridge | frozen | 38 | 1.836 [1.369, 2.536] | indistinguishable |
| GEARS-fitness | frozen | 39 | 1.856 [1.273, 2.856] | indistinguishable |
| scGPT-human-ridge | frozen | 40 | 1.880 [1.378, 2.642] | indistinguishable |
| Geneformer-v2-ridge | frozen | 41 | 1.891 [1.401, 2.653] | indistinguishable |
| scGPT-pancancer-ridge | frozen | 42 | 1.894 [1.386, 2.666] | indistinguishable |
| ESM2-ridge | frozen | 43 | 1.913 [1.413, 2.632] | indistinguishable |
| scPRINT-ridge | frozen | 44 | 1.980 [1.412, 2.879] | indistinguishable |
| GenePert | frozen | 45 | 2.006 [1.337, 2.916] | indistinguishable |
| GenePT-ridge | frozen | 46 | 2.138 [1.509, 3.154] | indistinguishable |
| DeKegel-RF | frozen | 47 | 2.347 [1.422, 3.822] | indistinguishable |

### dev, k = 50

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
| GeneCompass-ridge | k-shot | 11 | 0.533 [0.365, 0.715] | indistinguishable |
| scGPT-human-ridge | k-shot | 12 | 0.564 [0.387, 0.765] | indistinguishable |
| scGPT-pancancer-ridge | k-shot | 13 | 0.572 [0.389, 0.778] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 14 | 0.588 [0.412, 0.793] | indistinguishable |
| NG-MC | k-shot | 15 | 0.595 [0.421, 0.811] | indistinguishable |
| scPRINT-ridge | k-shot | 16 | 0.622 [0.430, 0.858] | indistinguishable |
| AE-Linear | k-shot | 17 | 0.626 [0.461, 0.815] | indistinguishable |
| ESM2-ridge | k-shot | 18 | 0.631 [0.431, 0.864] | indistinguishable |
| scGPT-PCA-ridge | k-shot | 19 | 0.655 [0.488, 0.850] | indistinguishable |
| GenePT-ridge | k-shot | 20 | 0.672 [0.470, 0.916] | indistinguishable |
| GenePert | k-shot | 21 | 0.889 [0.644, 1.213] | indistinguishable |
| NetProp | k-shot | 22 | 0.988 [0.973, 0.998] | indistinguishable |
| MID | frozen | 23 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 23 | 1.000 [1.000, 1.000] | indistinguishable |
| DeKegel-RF | k-shot | 25 | 1.003 [0.684, 1.468] | indistinguishable |
| Opal-v1-API-K562 | frozen | 26 | 1.011 [1.003, 1.022] | indistinguishable |
| GEARS-fitness | k-shot | 27 | 1.091 [0.746, 1.587] | indistinguishable |
| MIN | frozen | 28 | 1.206 [0.928, 1.616] | indistinguishable |
| ADD | frozen | 29 | 1.318 [0.969, 1.769] | indistinguishable |
| NG-MC | frozen | 30 | 1.413 [1.023, 1.918] | indistinguishable |
| Geneformer-104M-ridge | frozen | 31 | 1.512 [1.095, 2.071] | indistinguishable |
| scGPT-PCA-ridge | frozen | 32 | 1.571 [1.128, 2.163] | indistinguishable |
| AE-Linear | frozen | 33 | 1.620 [1.169, 2.191] | indistinguishable |
| Singles-ridge | frozen | 34 | 1.659 [1.200, 2.398] | indistinguishable |
| scBIG-module-ridge | frozen | 35 | 1.729 [1.238, 2.506] | indistinguishable |
| scFoundation-ridge | frozen | 36 | 1.822 [1.357, 2.509] | indistinguishable |
| GeneCompass-ridge | frozen | 37 | 1.832 [1.358, 2.554] | indistinguishable |
| UCE-33L-ridge | frozen | 38 | 1.838 [1.372, 2.537] | indistinguishable |
| GEARS-fitness | frozen | 39 | 1.857 [1.274, 2.854] | indistinguishable |
| scGPT-human-ridge | frozen | 40 | 1.882 [1.380, 2.645] | indistinguishable |
| Geneformer-v2-ridge | frozen | 41 | 1.893 [1.403, 2.655] | indistinguishable |
| scGPT-pancancer-ridge | frozen | 42 | 1.896 [1.390, 2.667] | indistinguishable |
| ESM2-ridge | frozen | 43 | 1.916 [1.415, 2.634] | indistinguishable |
| scPRINT-ridge | frozen | 44 | 1.982 [1.415, 2.882] | indistinguishable |
| GenePert | frozen | 45 | 2.008 [1.337, 2.918] | indistinguishable |
| GenePT-ridge | frozen | 46 | 2.140 [1.509, 3.156] | indistinguishable |
| DeKegel-RF | frozen | 47 | 2.348 [1.425, 3.825] | indistinguishable |

### test, k = 0 (zero-shot)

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

### test, k = 5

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
| MID | frozen | 9 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 9 | 1.000 [1.000, 1.000] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 11 | 1.023 [0.761, 1.296] | indistinguishable |
| scGPT-human-ridge | k-shot | 12 | 1.056 [0.775, 1.337] | indistinguishable |
| MIN | k-shot | 13 | 1.062 [0.806, 1.380] | indistinguishable |
| Opal-v1-API-K562 | frozen | 14 | 1.064 [1.000, 1.190] | indistinguishable |
| scGPT-pancancer-ridge | k-shot | 15 | 1.064 [0.777, 1.366] | indistinguishable |
| GeneCompass-ridge | k-shot | 16 | 1.102 [0.816, 1.405] | indistinguishable |
| AE-Linear | k-shot | 17 | 1.112 [0.802, 1.478] | indistinguishable |
| MIN | frozen | 18 | 1.123 [0.604, 2.143] | indistinguishable |
| scGPT-PCA-ridge | k-shot | 19 | 1.147 [0.837, 1.511] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 20 | 1.147 [0.837, 1.493] | indistinguishable |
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

### test, k = 10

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
| MID | frozen | 22 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 22 | 1.000 [1.000, 1.000] | indistinguishable |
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

### test, k = 20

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
| NG-MC | k-shot | 8 | 0.534 [0.270, 0.894] | indistinguishable |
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

### test, k = 50

4 labs, 31 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| ADD | k-shot | 1 | 0.445 [0.227, 0.740] |  |
| Singles-ridge | k-shot | 2 | 0.445 [0.227, 0.741] | indistinguishable |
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

### fresh, k = 0 (zero-shot)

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
| Singles-ridge | 11 | 1.052 [1.043, 1.062] | indistinguishable |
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

### fresh, k = 5

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  |
| MID | frozen | 2 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 2 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | frozen | 2 | 1.000 [1.000, 1.000] | indistinguishable |
| scPRINT-ridge | frozen | 5 | 1.017 [0.990, 1.044] | indistinguishable |
| scGPT-pancancer-ridge | frozen | 6 | 1.029 [0.997, 1.062] | indistinguishable |
| ESM2-ridge | frozen | 7 | 1.033 [0.995, 1.072] | indistinguishable |
| Geneformer-v2-ridge | frozen | 8 | 1.035 [0.998, 1.074] | indistinguishable |
| GeneCompass-ridge | frozen | 9 | 1.043 [1.013, 1.074] | indistinguishable |
| scGPT-human-ridge | frozen | 10 | 1.051 [1.029, 1.074] | indistinguishable |
| UCE-33L-ridge | frozen | 11 | 1.051 [1.012, 1.093] | indistinguishable |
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
| Geneformer-v2-ridge | k-shot | 29 | 1.267 [1.145, 1.403] | indistinguishable |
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

### fresh, k = 10

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  |
| MID | frozen | 2 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 2 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | frozen | 2 | 1.000 [1.000, 1.000] | indistinguishable |
| scPRINT-ridge | frozen | 5 | 1.016 [0.990, 1.044] | indistinguishable |
| scGPT-pancancer-ridge | frozen | 6 | 1.028 [0.997, 1.061] | indistinguishable |
| ESM2-ridge | frozen | 7 | 1.033 [0.996, 1.072] | indistinguishable |
| Geneformer-v2-ridge | frozen | 8 | 1.035 [0.998, 1.073] | indistinguishable |
| GeneCompass-ridge | frozen | 9 | 1.043 [1.013, 1.073] | indistinguishable |
| scGPT-human-ridge | frozen | 10 | 1.051 [1.029, 1.073] | indistinguishable |
| UCE-33L-ridge | frozen | 11 | 1.051 [1.012, 1.092] | indistinguishable |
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
| MIN | k-shot | 22 | 1.167 [1.107, 1.230] | indistinguishable |
| ADD | k-shot | 23 | 1.177 [1.122, 1.235] | indistinguishable |
| FS_LIN5_lam | k-shot | 24 | 1.190 [1.127, 1.257] | indistinguishable |
| Singles-ridge | k-shot | 25 | 1.191 [1.132, 1.252] | indistinguishable |
| UCE-33L-ridge | k-shot | 26 | 1.198 [1.134, 1.265] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 27 | 1.198 [1.138, 1.261] | indistinguishable |
| NG-MC | k-shot | 28 | 1.203 [1.150, 1.259] | indistinguishable |
| Geneformer-104M-ridge | k-shot | 29 | 1.207 [1.168, 1.246] | indistinguishable |
| scBIG-module-ridge | k-shot | 30 | 1.207 [1.155, 1.262] | indistinguishable |
| GeneCompass-ridge | k-shot | 31 | 1.212 [1.161, 1.265] | indistinguishable |
| scFoundation-ridge | k-shot | 32 | 1.212 [1.148, 1.278] | indistinguishable |
| AE-Linear | frozen | 33 | 1.214 [1.126, 1.310] | indistinguishable |
| scGPT-PCA-ridge | frozen | 34 | 1.217 [1.110, 1.333] | indistinguishable |
| scGPT-pancancer-ridge | k-shot | 35 | 1.217 [1.162, 1.276] | indistinguishable |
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

### fresh, k = 20

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| NetProp | k-shot | 1 | 1.000 [1.000, 1.000] |  |
| MID | frozen | 2 | 1.000 [1.000, 1.000] | indistinguishable |
| NetProp | frozen | 2 | 1.000 [1.000, 1.000] | indistinguishable |
| Opal-v1-API-K562 | frozen | 2 | 1.000 [1.000, 1.000] | indistinguishable |
| scPRINT-ridge | frozen | 5 | 1.017 [0.989, 1.045] | indistinguishable |
| scGPT-pancancer-ridge | frozen | 6 | 1.028 [0.996, 1.062] | indistinguishable |
| ESM2-ridge | frozen | 7 | 1.033 [0.994, 1.073] | indistinguishable |
| Geneformer-v2-ridge | frozen | 8 | 1.035 [0.998, 1.074] | indistinguishable |
| GeneCompass-ridge | frozen | 9 | 1.043 [1.013, 1.075] | indistinguishable |
| scGPT-human-ridge | frozen | 10 | 1.051 [1.028, 1.075] | indistinguishable |
| UCE-33L-ridge | frozen | 11 | 1.051 [1.011, 1.093] | indistinguishable |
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
| GEARS-fitness | frozen | 28 | 1.130 [1.114, 1.147] | indistinguishable |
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

### fresh, k = 50

1 labs, 2 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| MIN | k-shot | 1 | 0.966 [0.934, 0.998] |  |
| FS_LIN5_lam | k-shot | 2 | 0.966 [0.933, 0.999] | indistinguishable |
| MID | k-shot | 3 | 0.967 [0.936, 0.998] | indistinguishable |
| Opal-v1-API-K562 | k-shot | 3 | 0.967 [0.936, 0.998] | indistinguishable |
| Singles-ridge | k-shot | 5 | 0.968 [0.937, 0.999] | indistinguishable |
| ADD | k-shot | 6 | 0.968 [0.938, 0.999] | indistinguishable |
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
| UCE-33L-ridge | frozen | 30 | 1.052 [1.013, 1.092] | indistinguishable |
| Singles-ridge | frozen | 31 | 1.052 [1.045, 1.060] | indistinguishable |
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

## Shipped development pilot

### dev, k = 0 (zero-shot)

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

### dev, k = 5

16 labs, 16 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| MID | k-shot | 1 | 0.749 [0.462, 1.112] |  |
| Opal-v1-API-K562 | k-shot | 2 | 0.760 [0.465, 1.125] | indistinguishable |
| ADD | k-shot | 3 | 0.764 [0.449, 1.152] | indistinguishable |
| Singles-ridge | k-shot | 4 | 0.814 [0.530, 1.176] | indistinguishable |
| MIN | k-shot | 5 | 0.835 [0.552, 1.201] | indistinguishable |
| UCE-33L-ridge | k-shot | 6 | 0.864 [0.570, 1.248] | indistinguishable |
| scFoundation-ridge | k-shot | 7 | 0.864 [0.568, 1.235] | indistinguishable |
| FS_LIN5_lam | k-shot | 8 | 0.910 [0.596, 1.346] | indistinguishable |
| scBIG-module-ridge | k-shot | 9 | 0.953 [0.671, 1.302] | indistinguishable |
| GeneCompass-ridge | k-shot | 10 | 0.969 [0.680, 1.347] |  |
| scGPT-human-ridge | k-shot | 11 | 0.976 [0.663, 1.405] | indistinguishable |
| Geneformer-v2-ridge | k-shot | 12 | 0.982 [0.675, 1.400] |  |
| scGPT-pancancer-ridge | k-shot | 13 | 0.999 [0.681, 1.414] | indistinguishable |
| NetProp | k-shot | 14 | 0.999 [0.997, 1.000] | indistinguishable |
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

### dev, k = 10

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

### dev, k = 20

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
| GeneCompass-ridge | frozen | 36 | 1.738 [1.251, 2.382] |  |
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

### dev, k = 50

16 labs, 16 units.

| Method | Variant | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | --- | ---: | ---: | --- |
| ADD | k-shot | 1 | 0.410 [0.239, 0.618] |  |
| Singles-ridge | k-shot | 2 | 0.411 [0.241, 0.619] | indistinguishable |
| MID | k-shot | 3 | 0.411 [0.241, 0.619] | indistinguishable |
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

## Published historical rows

### dev, k = 0 (zero-shot)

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

### dev, k = 10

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

### dev, k = 20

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

### dev, k = 50

18 labs, 18 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| NET_ATT | 1 | 0.410 [0.299, 0.541] |  |
| FS_LIN5_lam | 2 | 0.427 [0.281, 0.601] | indistinguishable |
| FS_GBM | 3 | 0.431 [0.296, 0.590] | indistinguishable |
| FS_MLP | 4 | 0.433 [0.285, 0.609] | indistinguishable |
| FS_LIN5x | 5 | 0.433 [0.287, 0.608] | indistinguishable |
| FS_GRAPH | 6 | 0.435 [0.284, 0.615] | indistinguishable |
| FS_EMB_GenePT | 7 | 0.436 [0.285, 0.618] | indistinguishable |
| NET_MLP | 8 | 0.438 [0.318, 0.582] | indistinguishable |
| FS_EMB_Geneformer | 9 | 0.438 [0.288, 0.617] | indistinguishable |
| FS_EMB_scGPT | 10 | 0.438 [0.286, 0.620] | indistinguishable |
| MID | 11 | 1.000 [1.000, 1.000] |  |
| MIN | 12 | 1.134 [0.830, 1.597] |  |
| ADD | 13 | 1.389 [1.095, 1.767] |  |

### test, k = 0 (zero-shot)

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

### test, k = 10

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

### test, k = 20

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

### test, k = 50

4 labs, 31 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| NET_MLP | 1 | 0.381 [0.176, 0.629] |  |
| NET_ATT | 2 | 0.381 [0.176, 0.630] | indistinguishable |
| FS_LIN5_lam | 3 | 0.393 [0.181, 0.655] | indistinguishable |
| FS_LIN5x | 4 | 0.410 [0.183, 0.674] | indistinguishable |
| FS_GRAPH | 5 | 0.416 [0.184, 0.688] | indistinguishable |
| FS_EMB_scGPT | 6 | 0.417 [0.186, 0.688] | indistinguishable |
| FS_EMB_GenePT | 7 | 0.418 [0.186, 0.687] | indistinguishable |
| FS_EMB_Geneformer | 8 | 0.419 [0.188, 0.688] | indistinguishable |
| FS_GBM | 9 | 0.419 [0.187, 0.696] | indistinguishable |
| FS_MLP | 10 | 0.420 [0.189, 0.691] | indistinguishable |
| MID | 11 | 1.000 [1.000, 1.000] | indistinguishable |
| MIN | 12 | 1.172 [0.727, 2.094] | indistinguishable |
| ADD | 13 | 1.265 [0.604, 2.067] | indistinguishable |

### fresh, k = 0 (zero-shot)

1 labs, 2 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| MID | 1 | 1.000 [1.000, 1.000] |  |
| ADD | 2 | 1.028 [1.003, 1.054] | indistinguishable |
| MIN | 3 | 1.177 [1.170, 1.183] | indistinguishable |

### fresh, k = 5

1 labs, 2 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| MID | 1 | 1.000 [1.000, 1.000] |  |
| ADD | 2 | 1.028 [1.003, 1.055] | indistinguishable |
| MIN | 3 | 1.177 [1.170, 1.184] | indistinguishable |
| FS_LIN5_lam | 4 | 1.350 [1.155, 1.577] | indistinguishable |

### fresh, k = 20

1 labs, 2 units.

| Method | Point rank | MSE / MID [95% CI] | vs point leader |
| --- | ---: | ---: | --- |
| MID | 1 | 1.000 [1.000, 1.000] |  |
| ADD | 2 | 1.029 [1.003, 1.055] | indistinguishable |
| FS_LIN5_lam | 3 | 1.046 [0.950, 1.151] | indistinguishable |
| MIN | 4 | 1.177 [1.170, 1.184] | indistinguishable |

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
| historical | dev/0 | fresh/0 | 3 | 0.333 |
| historical | dev/0 | test/0 | 10 | 0.867 |
| historical | dev/10 | test/10 | 13 | 0.897 |
| historical | dev/20 | fresh/20 | 4 | 0.000 |
| historical | dev/20 | test/20 | 13 | 0.897 |
| historical | dev/50 | test/50 | 13 | 0.513 |
| historical | fresh/0 | test/0 | 3 | 0.333 |
| historical | fresh/20 | test/20 | 4 | 0.000 |
