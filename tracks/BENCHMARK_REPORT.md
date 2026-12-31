<!-- SPDX-License-Identifier: GPL-3.0-only -->
# Benchmark report

Headline scores are copied from the frozen receipts. The diagnostics describe sensitivity and coverage within the frozen cohorts. [Machine-readable summary](benchmark_summary.json) · [Benchmark specification](../BENCHMARK_SPEC.md)

Raw and gzip KB are bytes divided by 1,024. The RAM heading retains the standard receipt field name; the frozen Norman and EmeraldBay worker measurements use binary MiB. A dash means the standardized measurement was unavailable.

## growth-blind

Call a gain screen-robust only if its adapted ratio is lower in every paired leave-one-screen-out comparison and its aggregate k=0 ratio is at most 1. These four omissions measure sensitivity. They do not give a population confidence interval.

Growth-blind uses Python `tracemalloc` and reports peak traced MiB in its own column. `OPAL_V2_GROWTH` recorded a pair-order discrepancy of 0.0236.

| Entrant | Published score | Params | Raw KB | Gzip KB | Fit CPU s | Infer/Score CPU s | Peak RAM MB | Symmetry max abs Δ | Combined CPU s | Peak traced MiB | Infer ms/pair |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ADD | 132.716 | 6 | 0.000 | 0.000 | 0.0000 | 2.3594 | — | 0 | — | 37.90 | — |
| FS_LIN5_LAM | 113.822 | 6 | 0.000 | 0.000 | 0.0000 | 2.1719 | — | 0 | — | 37.89 | — |
| MAX_ABS | 111.128 | 6 | 0.000 | 0.000 | 0.0000 | 2.4844 | — | 0 | — | 40.19 | — |
| MID | 136.04 | 6 | 0.000 | 0.000 | 0.0000 | 2.5312 | — | 0 | — | 37.90 | — |
| MIN | 124.416 | 6 | 0.000 | 0.000 | 0.0000 | 2.2656 | — | 0 | — | 37.90 | — |
| OPAL_V1_GROWTH | 127.803 | 16 | 0.237 | 0.180 | 0.0156 | 3.0156 | — | 0 | — | 40.19 | — |
| OPAL_V2_GROWTH | 146.752 | 36,269 | 567.776 | 169.524 | 41.2031 | 198.1719 | — | 0.02356 | — | 917.59 | — |
| SINGLES_RIDGE | 127.593 | 12 | 0.135 | 0.115 | 0.0156 | 3.2500 | — | 0 | — | 40.19 | — |
| TRAIN_MEAN | 13.5859 | 1 | 0.000 | 0.000 | 0.0000 | 1.5938 | — | 0 | — | 35.76 | — |
| ZERO | 7.2881 | 0 | 0.000 | 0.000 | 0.0000 | 1.4688 | — | 0 | — | 35.75 | — |

### Screen and leave-one-screen-out sensitivity

Each screen value uses the adapted budgets 5, 10, 20 and 50. LOSO columns show the adapted score over the remaining three screens.

| Entrant | Screen | Adapted screen score | k=0 ratio | k=5 ratio | k=10 ratio | k=20 ratio | k=50 ratio | LOSO without this screen | LOSO range |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| ADD | SPIDR25 | 259.8898 | 2.2092 | 0.7583 | 0.4294 | 0.2875 | 0.2341 | 106.0799 | 106.0799–154.0421 |
| ADD | CHYMERA20 | 84.8731 | 1.3066 | 1.4337 | 1.3494 | 1.0616 | 0.9383 | 154.0421 | 106.0799–154.0421 |
| ADD | SLC25 | 108.8111 | 0.9680 | 1.0710 | 0.9197 | 0.8820 | 0.8211 | 141.7985 | 106.0799–154.0421 |
| ADD | TANG22 | 129.2574 | 1.2440 | 1.1024 | 0.7440 | 0.7057 | 0.6189 | 133.8888 | 106.0799–154.0421 |
| FS_LIN5_LAM | SPIDR25 | 299.4894 | 1.0000 | 0.4521 | 0.3861 | 0.2952 | 0.2413 | 82.4470 | 82.4470–135.4029 |
| FS_LIN5_LAM | CHYMERA20 | 84.4685 | 1.0000 | 1.4577 | 1.3530 | 1.0596 | 0.9399 | 125.7198 | 82.4470–135.4029 |
| FS_LIN5_LAM | SLC25 | 67.6116 | 1.0000 | 3.7483 | 1.5155 | 1.0416 | 0.8088 | 135.4029 | 82.4470–135.4029 |
| FS_LIN5_LAM | TANG22 | 98.1315 | 1.0000 | 2.5088 | 0.9431 | 0.7157 | 0.6368 | 119.5912 | 82.4470–135.4029 |
| MAX_ABS | SPIDR25 | 314.1394 | 0.4764 | 0.3951 | 0.3670 | 0.2792 | 0.2536 | 78.5945 | 78.5945–135.3509 |
| MAX_ABS | CHYMERA20 | 83.0716 | 1.1707 | 1.4769 | 1.3876 | 1.0757 | 0.9525 | 122.4472 | 78.5945–135.3509 |
| MAX_ABS | SLC25 | 61.5056 | 1.3875 | 1.7673 | 1.7064 | 1.5803 | 1.4663 | 135.3509 | 78.5945–135.3509 |
| MAX_ABS | TANG22 | 95.0187 | 4.5741 | 1.9528 | 1.1392 | 0.7956 | 0.6931 | 117.0837 | 78.5945–135.3509 |
| MID | SPIDR25 | 294.7650 | 1.0000 | 0.4908 | 0.3943 | 0.2888 | 0.2370 | 105.1312 | 105.1312–158.7741 |
| MID | CHYMERA20 | 85.5719 | 1.0000 | 1.3802 | 1.3500 | 1.0656 | 0.9393 | 158.7741 | 105.1312–158.7741 |
| MID | SLC25 | 107.8783 | 1.0000 | 1.0690 | 0.9699 | 0.8832 | 0.8063 | 146.9757 | 105.1312–158.7741 |
| MID | TANG22 | 125.8720 | 1.0000 | 1.1093 | 0.8232 | 0.6990 | 0.6241 | 139.6091 | 105.1312–158.7741 |
| MIN | SPIDR25 | 305.4579 | 0.4746 | 0.4260 | 0.3821 | 0.2932 | 0.2407 | 92.2253 | 92.2253–140.8932 |
| MIN | CHYMERA20 | 85.6705 | 1.0464 | 1.3592 | 1.3563 | 1.0709 | 0.9404 | 140.8932 | 92.2253–140.8932 |
| MIN | SLC25 | 89.8498 | 2.7402 | 1.5254 | 1.2226 | 1.0051 | 0.8186 | 138.6739 | 92.2253–140.8932 |
| MIN | TANG22 | 101.9064 | 4.5810 | 1.8822 | 1.0545 | 0.7342 | 0.6363 | 132.9739 | 92.2253–140.8932 |
| OPAL_V1_GROWTH | SPIDR25 | 257.7846 | 1.4152 | 0.7735 | 0.4299 | 0.2900 | 0.2348 | 101.1507 | 101.1507–146.8013 |
| OPAL_V1_GROWTH | CHYMERA20 | 84.3284 | 0.9966 | 1.4819 | 1.3465 | 1.0563 | 0.9382 | 146.8013 | 101.1507–146.8013 |
| OPAL_V1_GROWTH | SLC25 | 101.9886 | 10.8138 | 1.2576 | 0.9990 | 0.8930 | 0.8238 | 137.7857 | 101.1507–146.8013 |
| OPAL_V1_GROWTH | TANG22 | 120.3320 | 3.9085 | 1.4305 | 0.7651 | 0.7029 | 0.6200 | 130.3950 | 101.1507–146.8013 |
| OPAL_V2_GROWTH | SPIDR25 | 281.0870 | 0.9949 | 0.5054 | 0.4077 | 0.3183 | 0.2442 | 118.1672 | 118.1672–161.8527 |
| OPAL_V2_GROWTH | CHYMERA20 | 109.3884 | 0.9825 | 0.9516 | 0.9284 | 0.8973 | 0.8810 | 161.8527 | 118.1672–161.8527 |
| OPAL_V2_GROWTH | SLC25 | 115.3646 | 1.0000 | 0.9144 | 0.8894 | 0.8473 | 0.8193 | 159.0082 | 118.1672–161.8527 |
| OPAL_V2_GROWTH | TANG22 | 130.7515 | 1.0176 | 1.0364 | 0.7920 | 0.7053 | 0.5910 | 152.5088 | 118.1672–161.8527 |
| SINGLES_RIDGE | SPIDR25 | 257.6862 | 1.4055 | 0.7746 | 0.4300 | 0.2900 | 0.2348 | 100.9415 | 100.9415–146.4893 |
| SINGLES_RIDGE | CHYMERA20 | 84.3108 | 0.9960 | 1.4832 | 1.3465 | 1.0562 | 0.9382 | 146.4893 | 100.9415–146.4893 |
| SINGLES_RIDGE | SLC25 | 101.6008 | 11.0545 | 1.2708 | 1.0028 | 0.8938 | 0.8239 | 137.6579 | 100.9415–146.4893 |
| SINGLES_RIDGE | TANG22 | 120.0686 | 4.0159 | 1.4412 | 0.7661 | 0.7029 | 0.6200 | 130.2038 | 100.9415–146.4893 |
| TRAIN_MEAN | SPIDR25 | 29.2849 | 18.2998 | 3.5967 | 3.4451 | 3.3816 | 3.2449 | 10.5173 | 8.7680–23.7418 |
| TRAIN_MEAN | CHYMERA20 | 50.5429 | 8.2351 | 2.1192 | 2.0469 | 1.9062 | 1.8532 | 8.7680 | 8.7680–23.7418 |
| TRAIN_MEAN | SLC25 | 9.0414 | 34.9588 | 11.5698 | 11.3227 | 10.7710 | 10.6052 | 15.5611 | 8.7680–23.7418 |
| TRAIN_MEAN | TANG22 | 2.5458 | 170.0112 | 43.4047 | 39.3710 | 38.4422 | 36.2412 | 23.7418 | 8.7680–23.7418 |
| ZERO | SPIDR25 | 12.0593 | 8.2923 | 8.2924 | 8.2923 | 8.2923 | 8.2924 | 6.1619 | 5.0546–13.5801 |
| ZERO | CHYMERA20 | 21.8468 | 4.5798 | 4.5779 | 4.5760 | 4.5788 | 4.5766 | 5.0546 | 5.0546–13.5801 |
| ZERO | SLC25 | 9.5060 | 10.5193 | 10.5201 | 10.5190 | 10.5197 | 10.5200 | 6.6704 | 5.0546–13.5801 |
| ZERO | TANG22 | 1.1266 | 88.7662 | 88.8106 | 88.7584 | 88.7864 | 88.7106 | 13.5801 | 5.0546–13.5801 |

## norman-expression

Use the registered ADD reference for practical improvement: Norman Score >103 and both component scores >102, with the k=0 and 0-seen composite ratios at most 1. Claims between entrants need paired uncertainty. Frozen aggregates cannot support a pair-level bootstrap. Future receipts need paired per-pair residuals and draw assignments, with dependence accounted for.

Norman's worker records combined CPU time, including fit and inference, in one field.

| Entrant | Published score | Params | Raw KB | Gzip KB | Fit CPU s | Infer/Score CPU s | Peak RAM MB | Symmetry max abs Δ | Combined CPU s | Peak traced MiB | Infer ms/pair |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ADD | 100 | 0 | 0.000 | 0.000 | — | — | 146.35 | 0 | 0.5518 | — | — |
| CPA_BIOLORD_CPU | 105.415 | 214,080 | 836.730 | 780.947 | — | — | 154.00 | 0 | 29.8467 | — | — |
| GEARS_LITE_CPU | 108.338 | 214,432 | 838.799 | 782.516 | — | — | 157.53 | 0 | 31.4918 | — | — |
| MAX_ABS | 98.5581 | 0 | 0.000 | 0.000 | — | — | 152.18 | 0 | 0.7657 | — | — |
| MID | 67.0388 | 0 | 0.000 | 0.000 | — | — | 146.14 | 0 | 0.5789 | — | — |
| OPAL_V1_KERNEL | 116.434 | 924,287 | 7223.338 | 6920.425 | — | — | 189.56 | 4.441e-16 | 14.5014 | — | — |
| OPAL_V2_NORMAN | 138.564 | 23,560 | 48.436 | 44.003 | — | — | 292.28 | 4.441e-16 | 20.7885 | — | — |
| PCA_LINEAR_RIDGE | 98.5391 | 350,559 | 1369.621 | 1275.481 | — | — | 173.12 | 0 | 31.8865 | — | — |
| SCLAMBDA_LATENT_CPU | 88.1125 | 256,704 | 1003.238 | 936.026 | — | — | 154.39 | 0 | 29.0496 | — | — |
| SINGLES_RIDGE | 112.943 | 21,246 | 83.471 | 76.810 | — | — | 157.94 | 0 | 3.7189 | — | — |
| TRAIN_MEAN | 29.1987 | 10,623 | 41.748 | 39.078 | — | — | 147.07 | 0 | 0.7467 | — | — |
| ZERO | 21.6128 | 0 | 0.000 | 0.000 | — | — | 146.62 | 0 | 0.5797 | — | — |

### Few-shot budgets

| Entrant | k | All-gene ratio | Top-20 DE ratio | Norman score |
| --- | ---: | ---: | ---: | ---: |
| ADD | 0 | 1.0000 | 1.0000 | 100.0000 |
| ADD | 5 | 1.0000 | 1.0000 | 100.0000 |
| ADD | 10 | 1.0000 | 1.0000 | 100.0000 |
| ADD | 20 | 1.0000 | 1.0000 | 100.0000 |
| ADD | 50 | 1.0000 | 1.0000 | 100.0000 |
| CPA_BIOLORD_CPU | 0 | 1.0000 | 1.0000 | 100.0000 |
| CPA_BIOLORD_CPU | 5 | 1.0083 | 0.9426 | 102.5750 |
| CPA_BIOLORD_CPU | 10 | 0.9931 | 0.8906 | 106.3294 |
| CPA_BIOLORD_CPU | 20 | 0.9736 | 0.8878 | 107.5614 |
| CPA_BIOLORD_CPU | 50 | 0.9652 | 0.8415 | 110.9573 |
| GEARS_LITE_CPU | 0 | 1.0000 | 1.0000 | 100.0000 |
| GEARS_LITE_CPU | 5 | 1.0689 | 0.9520 | 99.1295 |
| GEARS_LITE_CPU | 10 | 1.0180 | 0.8518 | 107.3905 |
| GEARS_LITE_CPU | 20 | 0.9706 | 0.7800 | 114.9301 |
| GEARS_LITE_CPU | 50 | 0.9332 | 0.7201 | 121.9818 |
| MAX_ABS | 0 | 0.9634 | 1.0686 | 98.5581 |
| MAX_ABS | 5 | 0.9634 | 1.0686 | 98.5581 |
| MAX_ABS | 10 | 0.9634 | 1.0686 | 98.5581 |
| MAX_ABS | 20 | 0.9634 | 1.0686 | 98.5581 |
| MAX_ABS | 50 | 0.9634 | 1.0686 | 98.5581 |
| MID | 0 | 1.0214 | 2.1784 | 67.0388 |
| MID | 5 | 1.0214 | 2.1784 | 67.0388 |
| MID | 10 | 1.0214 | 2.1784 | 67.0388 |
| MID | 20 | 1.0214 | 2.1784 | 67.0388 |
| MID | 50 | 1.0214 | 2.1784 | 67.0388 |
| OPAL_V1_KERNEL | 0 | 1.0000 | 1.0000 | 100.0000 |
| OPAL_V1_KERNEL | 5 | 1.0779 | 0.8622 | 103.7314 |
| OPAL_V1_KERNEL | 10 | 0.9951 | 0.7614 | 114.8831 |
| OPAL_V1_KERNEL | 20 | 0.9286 | 0.6972 | 124.2750 |
| OPAL_V1_KERNEL | 50 | 0.8453 | 0.5666 | 144.4937 |
| OPAL_V2_NORMAN | 0 | 0.8713 | 0.8244 | 117.9883 |
| OPAL_V2_NORMAN | 5 | 0.8327 | 0.7043 | 130.5822 |
| OPAL_V2_NORMAN | 10 | 0.8142 | 0.6562 | 136.8056 |
| OPAL_V2_NORMAN | 20 | 0.7866 | 0.5940 | 146.2969 |
| OPAL_V2_NORMAN | 50 | 0.7375 | 0.4941 | 165.6522 |
| PCA_LINEAR_RIDGE | 0 | 1.0000 | 1.0000 | 100.0000 |
| PCA_LINEAR_RIDGE | 5 | 1.2020 | 0.9419 | 93.9832 |
| PCA_LINEAR_RIDGE | 10 | 1.2106 | 0.9019 | 95.7018 |
| PCA_LINEAR_RIDGE | 20 | 1.1697 | 0.8938 | 97.8038 |
| PCA_LINEAR_RIDGE | 50 | 1.0734 | 0.8352 | 105.6130 |
| SCLAMBDA_LATENT_CPU | 0 | 1.0000 | 1.0000 | 100.0000 |
| SCLAMBDA_LATENT_CPU | 5 | 1.5206 | 1.4170 | 68.1260 |
| SCLAMBDA_LATENT_CPU | 10 | 1.2686 | 1.2555 | 79.2372 |
| SCLAMBDA_LATENT_CPU | 20 | 1.1461 | 1.0764 | 90.0321 |
| SCLAMBDA_LATENT_CPU | 50 | 0.9623 | 0.8702 | 109.2817 |
| SINGLES_RIDGE | 0 | 1.0000 | 1.0000 | 100.0000 |
| SINGLES_RIDGE | 5 | 0.9837 | 0.8749 | 107.7946 |
| SINGLES_RIDGE | 10 | 0.9654 | 0.7886 | 114.6109 |
| SINGLES_RIDGE | 20 | 0.9483 | 0.7505 | 118.5341 |
| SINGLES_RIDGE | 50 | 0.9128 | 0.6956 | 125.4985 |
| TRAIN_MEAN | 0 | 2.6427 | 8.1009 | 21.6128 |
| TRAIN_MEAN | 5 | 1.9984 | 5.7216 | 29.5733 |
| TRAIN_MEAN | 10 | 1.8528 | 5.2924 | 31.9348 |
| TRAIN_MEAN | 20 | 1.8045 | 5.4149 | 31.9911 |
| TRAIN_MEAN | 50 | 1.7505 | 5.4078 | 32.5020 |
| ZERO | 0 | 2.6427 | 8.1009 | 21.6128 |
| ZERO | 5 | 2.6427 | 8.1009 | 21.6128 |
| ZERO | 10 | 2.6427 | 8.1009 | 21.6128 |
| ZERO | 20 | 2.6427 | 8.1009 | 21.6128 |
| ZERO | 50 | 2.6427 | 8.1009 | 21.6128 |

### Transfer regimes

The seen-gene regimes use the full DEV fit. Full LOCO is the separate leave-one-combination-out diagnostic.

| Entrant | Regime | All-gene ratio | Top-20 DE ratio |
| --- | --- | ---: | ---: |
| ADD | all | 1.0000 | 1.0000 |
| ADD | 0-seen | 1.0000 | 1.0000 |
| ADD | 1-seen | 1.0000 | 1.0000 |
| ADD | 2-seen | 1.0000 | 1.0000 |
| ADD | Full LOCO | 1.0000 | 1.0000 |
| CPA_BIOLORD_CPU | all | 0.9585 | 0.8471 |
| CPA_BIOLORD_CPU | 0-seen | 1.0014 | 0.8917 |
| CPA_BIOLORD_CPU | 1-seen | 0.9613 | 0.9034 |
| CPA_BIOLORD_CPU | 2-seen | 0.9173 | 0.5993 |
| CPA_BIOLORD_CPU | Full LOCO | 0.8422 | 0.7465 |
| GEARS_LITE_CPU | all | 0.9065 | 0.6860 |
| GEARS_LITE_CPU | 0-seen | 1.0015 | 0.7471 |
| GEARS_LITE_CPU | 1-seen | 0.8728 | 0.7135 |
| GEARS_LITE_CPU | 2-seen | 0.9026 | 0.5405 |
| GEARS_LITE_CPU | Full LOCO | 0.8389 | 0.7057 |
| MAX_ABS | all | 0.9634 | 1.0686 |
| MAX_ABS | 0-seen | 0.8293 | 0.7938 |
| MAX_ABS | 1-seen | 0.9448 | 1.0250 |
| MAX_ABS | 2-seen | 1.1144 | 1.4085 |
| MAX_ABS | Full LOCO | 1.0391 | 1.2574 |
| MID | all | 1.0214 | 2.1784 |
| MID | 0-seen | 0.8547 | 2.6297 |
| MID | 1-seen | 1.0496 | 2.0303 |
| MID | 2-seen | 1.0961 | 2.4808 |
| MID | Full LOCO | 1.0097 | 2.3008 |
| OPAL_V1_KERNEL | all | 0.8072 | 0.5175 |
| OPAL_V1_KERNEL | 0-seen | 0.9435 | 0.6759 |
| OPAL_V1_KERNEL | 1-seen | 0.7840 | 0.5187 |
| OPAL_V1_KERNEL | 2-seen | 0.7463 | 0.4152 |
| OPAL_V1_KERNEL | Full LOCO | 0.6827 | 0.4908 |
| OPAL_V2_NORMAN | all | 0.7128 | 0.4622 |
| OPAL_V2_NORMAN | 0-seen | 0.7786 | 0.5780 |
| OPAL_V2_NORMAN | 1-seen | 0.7003 | 0.4704 |
| OPAL_V2_NORMAN | 2-seen | 0.6864 | 0.3589 |
| OPAL_V2_NORMAN | Full LOCO | 0.6541 | 0.5132 |
| PCA_LINEAR_RIDGE | all | 1.0408 | 0.8386 |
| PCA_LINEAR_RIDGE | 0-seen | 1.0993 | 0.7302 |
| PCA_LINEAR_RIDGE | 1-seen | 1.0857 | 0.9231 |
| PCA_LINEAR_RIDGE | 2-seen | 0.8940 | 0.5743 |
| PCA_LINEAR_RIDGE | Full LOCO | 0.8482 | 0.6534 |
| SCLAMBDA_LATENT_CPU | all | 0.9422 | 0.8610 |
| SCLAMBDA_LATENT_CPU | 0-seen | 0.9700 | 0.8239 |
| SCLAMBDA_LATENT_CPU | 1-seen | 0.9644 | 0.9489 |
| SCLAMBDA_LATENT_CPU | 2-seen | 0.8706 | 0.5391 |
| SCLAMBDA_LATENT_CPU | Full LOCO | 0.8867 | 0.8064 |
| SINGLES_RIDGE | all | 0.8910 | 0.6952 |
| SINGLES_RIDGE | 0-seen | 0.9053 | 0.7079 |
| SINGLES_RIDGE | 1-seen | 0.8916 | 0.7047 |
| SINGLES_RIDGE | 2-seen | 0.8781 | 0.6501 |
| SINGLES_RIDGE | Full LOCO | 0.8709 | 0.7284 |
| TRAIN_MEAN | all | 1.7398 | 5.3761 |
| TRAIN_MEAN | 0-seen | 1.4865 | 8.2314 |
| TRAIN_MEAN | 1-seen | 1.8101 | 4.6148 |
| TRAIN_MEAN | 2-seen | 1.7927 | 6.6002 |
| TRAIN_MEAN | Full LOCO | 1.6584 | 5.2431 |
| ZERO | all | 2.6427 | 8.1009 |
| ZERO | 0-seen | 2.2085 | 11.6674 |
| ZERO | 1-seen | 2.7299 | 6.9780 |
| ZERO | 2-seen | 2.8067 | 10.3041 |
| ZERO | Full LOCO | 2.4524 | 8.1261 |

## emeraldbay-chem

Against ADD use the registered Track A k=0 rule: ratio at most 0.900 and upper 95% bound below 1. Against ZERO or another entrant, require a paired cell-line interval on the MSE difference excluding zero and inspect Tracks B/C/D separately. Marginal ADD intervals alone cannot test that comparison.

The table below uses frozen v2.0.0 resources: Track A fit, Track A k=0 inference, and first fitted state before adaptation. See [v2.1 errata](V2_1_ERRATA.md#emeraldbay-resource-measurements) for both scopes and all measured values.

| Entrant | Published score | Params | Raw KB | Gzip KB | Fit CPU s | Infer/Score CPU s | Peak RAM MB | Symmetry max abs Δ | Combined CPU s | Peak traced MiB | Infer ms/pair |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ADD | 100 | 0 | 0.000 | 0.000 | 0.0000 | — | 304.65 | 0 | — | — | 0.0161 |
| BLISS_EXPR | 101.132 | 1 | 0.004 | 0.023 | 0.0314 | — | 304.66 | 0 | — | — | 0.0125 |
| CHEMCPA_STYLE | 244.089 | 39,192 | 153.094 | 140.607 | 0.2307 | — | 320.73 | 0 | — | — | 0.0173 |
| COMBOSC_STYLE | 236.577 | 35,872 | 140.125 | 130.340 | 0.8974 | — | 393.85 | 0 | — | — | 0.0129 |
| CPA_STYLE | 361.877 | 51,744 | 202.125 | 188.176 | 0.4368 | — | 322.68 | 0 | — | — | 0.0141 |
| DEEPCE_MULTIDCP_STYLE | 247.082 | 61,528 | 240.344 | 221.823 | 0.3996 | — | 328.02 | 0 | — | — | 0.0194 |
| LOEWE_EXPR | 232.985 | 2 | 0.008 | 0.027 | 0.0693 | — | 305.52 | 0 | — | — | 0.0144 |
| MAX_ABS | 124.399 | 0 | 0.000 | 0.000 | 0.0000 | — | 304.77 | 0 | — | — | 0.0346 |
| MID | 200.141 | 0 | 0.000 | 0.000 | 0.0000 | — | 294.18 | 0 | — | — | 0.0179 |
| OPAL_V1_EMERALDBAY | 231.138 | 1,864,704 | 7284.000 | 6755.984 | 0.1282 | — | 336.82 | 0 | — | — | 0.0988 |
| OPAL_V2_EMERALDBAY | 458.637 | 70,140 | 136.992 | 125.209 | 0.2672 | — | 459.46 | 1.11e-16 | — | — | 0.1180 |
| SINGLES_RIDGE | 251.036 | 3,072 | 12.000 | 11.209 | 0.0504 | — | 305.57 | 0 | — | — | 0.0114 |
| ZERO | 208.307 | 0 | 0.000 | 0.000 | 0.0000 | — | 298.53 | 0 | — | — | 0.0004 |

### Cell-line block-bootstrap intervals and transfer

The receipt stores marginal 95% intervals from 1,000 cell-line block draws. The Track A per-budget score interval reverses the bounds under 100 / ratio. The headline geometric mean needs joint bootstrap draws across budgets for an interval.

| Entrant | Track / budget | MSE/ADD | 95% ratio interval | 95% budget score interval | Cell lines beating ADD | Top-50 DE MSE | Pearson Δ r |
| --- | --- | ---: | --- | --- | ---: | ---: | ---: |
| ADD | A k=0 | 1.0000 | 1.0000–1.0000 | 100.0000–100.0000 | 0% of 12 | 0.4092 | 0.2665 |
| ADD | A k=2 | 1.0000 | 1.0000–1.0000 | 100.0000–100.0000 | 0% of 12 | 0.3951 | 0.2764 |
| ADD | A k=5 | 1.0000 | 1.0000–1.0000 | 100.0000–100.0000 | 0% of 12 | 0.4058 | 0.2629 |
| ADD | A k=10 | 1.0000 | 1.0000–1.0000 | 100.0000–100.0000 | 0% of 12 | 0.4098 | 0.2732 |
| ADD | B combo | 1.0000 | 1.0000–1.0000 | — | 0% of 12 | 0.4092 | 0.2665 |
| ADD | C drug | 1.0000 | 1.0000–1.0000 | — | 0% of 12 | 0.4092 | 0.2665 |
| ADD | D dose | 1.0000 | 1.0000–1.0000 | — | 0% of 12 | 0.3500 | 0.2243 |
| BLISS_EXPR | A k=0 | 0.9911 | 0.9738–1.0069 | 99.3131–102.6953 | 67% of 12 | 0.4319 | 0.2593 |
| BLISS_EXPR | A k=2 | 0.9887 | 0.9722–1.0035 | 99.6514–102.8548 | 67% of 12 | 0.4134 | 0.2693 |
| BLISS_EXPR | A k=5 | 0.9894 | 0.9690–1.0085 | 99.1616–103.2039 | 58% of 12 | 0.4271 | 0.2558 |
| BLISS_EXPR | A k=10 | 0.9860 | 0.9645–1.0061 | 99.3940–103.6832 | 67% of 12 | 0.4311 | 0.2662 |
| BLISS_EXPR | B combo | 1.0128 | 0.9952–1.0293 | — | 17% of 12 | 0.4555 | 0.2588 |
| BLISS_EXPR | C drug | 1.0144 | 0.9965–1.0308 | — | 17% of 12 | 0.4554 | 0.2589 |
| BLISS_EXPR | D dose | 0.9489 | 0.9325–0.9673 | — | 92% of 12 | 0.3305 | 0.2237 |
| CHEMCPA_STYLE | A k=0 | 0.4281 | 0.3458–0.5109 | 195.7401–289.2250 | 100% of 12 | 0.0904 | 0.5657 |
| CHEMCPA_STYLE | A k=2 | 0.4173 | 0.3392–0.4948 | 202.1165–294.8023 | 100% of 12 | 0.0891 | 0.5698 |
| CHEMCPA_STYLE | A k=5 | 0.4040 | 0.3278–0.4807 | 208.0411–305.0515 | 100% of 12 | 0.0883 | 0.5721 |
| CHEMCPA_STYLE | A k=10 | 0.3904 | 0.3195–0.4661 | 214.5466–313.0205 | 100% of 12 | 0.0888 | 0.5790 |
| CHEMCPA_STYLE | B combo | 0.7126 | 0.6624–0.7608 | — | 100% of 12 | 0.2319 | 0.2994 |
| CHEMCPA_STYLE | C drug | 0.7347 | 0.6863–0.7833 | — | 100% of 12 | 0.2444 | 0.2829 |
| CHEMCPA_STYLE | D dose | 0.6330 | 0.5962–0.6660 | — | 100% of 12 | 0.2905 | 0.2436 |
| COMBOSC_STYLE | A k=0 | 0.4428 | 0.3616–0.5229 | 191.2436–276.5743 | 100% of 12 | 0.1014 | 0.5372 |
| COMBOSC_STYLE | A k=2 | 0.4304 | 0.3541–0.5060 | 197.6314–282.4427 | 100% of 12 | 0.0989 | 0.5423 |
| COMBOSC_STYLE | A k=5 | 0.4165 | 0.3415–0.4928 | 202.9112–292.7894 | 100% of 12 | 0.0978 | 0.5453 |
| COMBOSC_STYLE | A k=10 | 0.4022 | 0.3325–0.4761 | 210.0420–300.7580 | 100% of 12 | 0.0981 | 0.5516 |
| COMBOSC_STYLE | B combo | 0.7112 | 0.6676–0.7529 | — | 100% of 12 | 0.2407 | 0.2759 |
| COMBOSC_STYLE | C drug | 0.7502 | 0.7076–0.7884 | — | 100% of 12 | 0.2593 | 0.2558 |
| COMBOSC_STYLE | D dose | 0.5811 | 0.5429–0.6162 | — | 100% of 12 | 0.2616 | 0.2663 |
| CPA_STYLE | A k=0 | 0.2979 | 0.2510–0.3452 | 289.6549–398.4135 | 100% of 12 | 0.1375 | 0.5984 |
| CPA_STYLE | A k=2 | 0.2847 | 0.2455–0.3242 | 308.4763–407.3721 | 100% of 12 | 0.1270 | 0.6192 |
| CPA_STYLE | A k=5 | 0.2677 | 0.2330–0.3058 | 326.9974–429.2646 | 100% of 12 | 0.1175 | 0.6358 |
| CPA_STYLE | A k=10 | 0.2568 | 0.2258–0.2923 | 342.1259–442.9153 | 100% of 12 | 0.1143 | 0.6488 |
| CPA_STYLE | B combo | 0.5743 | 0.5421–0.6133 | — | 100% of 12 | 0.3045 | 0.1553 |
| CPA_STYLE | C drug | 0.6470 | 0.6077–0.6934 | — | 100% of 12 | 0.3487 | 0.1128 |
| CPA_STYLE | D dose | 0.4911 | 0.4610–0.5240 | — | 100% of 12 | 0.2903 | 0.2110 |
| DEEPCE_MULTIDCP_STYLE | A k=0 | 0.4243 | 0.3402–0.5082 | 196.7587–293.9856 | 100% of 12 | 0.0808 | 0.5929 |
| DEEPCE_MULTIDCP_STYLE | A k=2 | 0.4124 | 0.3318–0.4906 | 203.8160–301.3852 | 100% of 12 | 0.0793 | 0.5972 |
| DEEPCE_MULTIDCP_STYLE | A k=5 | 0.3983 | 0.3186–0.4775 | 209.4302–313.8828 | 100% of 12 | 0.0785 | 0.6006 |
| DEEPCE_MULTIDCP_STYLE | A k=10 | 0.3849 | 0.3102–0.4628 | 216.0699–322.3412 | 100% of 12 | 0.0794 | 0.6081 |
| DEEPCE_MULTIDCP_STYLE | B combo | 0.8350 | 0.8014–0.8682 | — | 100% of 12 | 0.2936 | 0.2649 |
| DEEPCE_MULTIDCP_STYLE | C drug | 0.8969 | 0.8645–0.9293 | — | 100% of 12 | 0.3221 | 0.2495 |
| DEEPCE_MULTIDCP_STYLE | D dose | 0.7079 | 0.6688–0.7413 | — | 100% of 12 | 0.3307 | 0.2127 |
| LOEWE_EXPR | A k=0 | 0.4328 | 0.3945–0.4776 | 209.3619–253.4563 | 100% of 12 | 0.2720 | 0.2620 |
| LOEWE_EXPR | A k=2 | 0.4352 | 0.3966–0.4794 | 208.5804–252.1487 | 100% of 12 | 0.2693 | 0.2718 |
| LOEWE_EXPR | A k=5 | 0.4280 | 0.3962–0.4625 | 216.1929–252.3852 | 100% of 12 | 0.2684 | 0.2584 |
| LOEWE_EXPR | A k=10 | 0.4209 | 0.3918–0.4531 | 220.6836–255.2040 | 100% of 12 | 0.2702 | 0.2684 |
| LOEWE_EXPR | B combo | 0.4355 | 0.3971–0.4808 | — | 100% of 12 | 0.2750 | 0.2607 |
| LOEWE_EXPR | C drug | 0.4364 | 0.3987–0.4809 | — | 100% of 12 | 0.2755 | 0.2604 |
| LOEWE_EXPR | D dose | 0.4314 | 0.3925–0.4761 | — | 100% of 12 | 0.2722 | 0.2441 |
| MAX_ABS | A k=0 | 0.8055 | 0.7926–0.8197 | 121.9959–126.1647 | 100% of 12 | 0.3554 | 0.2405 |
| MAX_ABS | A k=2 | 0.8066 | 0.7929–0.8211 | 121.7806–126.1266 | 100% of 12 | 0.3462 | 0.2495 |
| MAX_ABS | A k=5 | 0.8024 | 0.7849–0.8198 | 121.9785–127.4034 | 100% of 12 | 0.3513 | 0.2370 |
| MAX_ABS | A k=10 | 0.8010 | 0.7804–0.8219 | 121.6698–128.1317 | 100% of 12 | 0.3522 | 0.2463 |
| MAX_ABS | B combo | 0.8055 | 0.7926–0.8197 | — | 100% of 12 | 0.3554 | 0.2405 |
| MAX_ABS | C drug | 0.8055 | 0.7926–0.8197 | — | 100% of 12 | 0.3554 | 0.2405 |
| MAX_ABS | D dose | 0.8003 | 0.7817–0.8212 | — | 100% of 12 | 0.3124 | 0.2111 |
| MID | A k=0 | 0.5031 | 0.4865–0.5228 | 191.2847–205.5549 | 100% of 12 | 0.2671 | 0.2665 |
| MID | A k=2 | 0.5033 | 0.4862–0.5236 | 190.9963–205.6929 | 100% of 12 | 0.2607 | 0.2764 |
| MID | A k=5 | 0.4994 | 0.4830–0.5190 | 192.6715–207.0472 | 100% of 12 | 0.2640 | 0.2629 |
| MID | A k=10 | 0.4929 | 0.4787–0.5108 | 195.7863–208.9202 | 100% of 12 | 0.2640 | 0.2732 |
| MID | B combo | 0.5031 | 0.4865–0.5228 | — | 100% of 12 | 0.2671 | 0.2665 |
| MID | C drug | 0.5031 | 0.4865–0.5228 | — | 100% of 12 | 0.2671 | 0.2665 |
| MID | D dose | 0.5038 | 0.4821–0.5310 | — | 100% of 12 | 0.2562 | 0.2243 |
| OPAL_V1_EMERALDBAY | A k=0 | 0.4339 | 0.3545–0.5059 | 197.6580–282.0687 | 100% of 12 | 0.1092 | 0.5404 |
| OPAL_V1_EMERALDBAY | A k=2 | 0.4367 | 0.3574–0.5077 | 196.9848–279.7731 | 100% of 12 | 0.1074 | 0.5435 |
| OPAL_V1_EMERALDBAY | A k=5 | 0.4343 | 0.3556–0.5086 | 196.5997–281.2126 | 100% of 12 | 0.1088 | 0.5409 |
| OPAL_V1_EMERALDBAY | A k=10 | 0.4257 | 0.3523–0.5012 | 199.5166–283.8108 | 100% of 12 | 0.1086 | 0.5475 |
| OPAL_V1_EMERALDBAY | B combo | 0.7328 | 0.6935–0.7705 | — | 100% of 12 | 0.2783 | 0.2815 |
| OPAL_V1_EMERALDBAY | C drug | 0.7981 | 0.7643–0.8293 | — | 100% of 12 | 0.3308 | 0.2584 |
| OPAL_V1_EMERALDBAY | D dose | 0.7227 | 0.6841–0.7560 | — | 100% of 12 | 0.3119 | 0.2483 |
| OPAL_V2_EMERALDBAY | A k=0 | 0.2278 | 0.1811–0.2728 | 366.5315–552.1424 | 100% of 12 | 0.0807 | 0.7267 |
| OPAL_V2_EMERALDBAY | A k=2 | 0.2242 | 0.1798–0.2658 | 376.2689–556.2053 | 100% of 12 | 0.0754 | 0.7319 |
| OPAL_V2_EMERALDBAY | A k=5 | 0.2160 | 0.1734–0.2583 | 387.2174–576.7060 | 100% of 12 | 0.0706 | 0.7396 |
| OPAL_V2_EMERALDBAY | A k=10 | 0.2049 | 0.1691–0.2435 | 410.7066–591.2620 | 100% of 12 | 0.0676 | 0.7491 |
| OPAL_V2_EMERALDBAY | B combo | 0.4202 | 0.3866–0.4557 | — | 100% of 12 | 0.2520 | 0.2977 |
| OPAL_V2_EMERALDBAY | C drug | 0.4300 | 0.3959–0.4664 | — | 100% of 12 | 0.2589 | 0.2702 |
| OPAL_V2_EMERALDBAY | D dose | 0.4096 | 0.3756–0.4465 | — | 100% of 12 | 0.2563 | 0.3318 |
| SINGLES_RIDGE | A k=0 | 0.3942 | 0.3681–0.4216 | 237.1787–271.6297 | 100% of 12 | 0.1978 | 0.4025 |
| SINGLES_RIDGE | A k=2 | 0.4058 | 0.3859–0.4275 | 233.9260–259.1400 | 100% of 12 | 0.1962 | 0.3923 |
| SINGLES_RIDGE | A k=5 | 0.3988 | 0.3808–0.4205 | 237.8340–262.5732 | 100% of 12 | 0.1919 | 0.3861 |
| SINGLES_RIDGE | A k=10 | 0.3947 | 0.3769–0.4159 | 240.4154–265.2874 | 100% of 12 | 0.1933 | 0.3962 |
| SINGLES_RIDGE | B combo | 0.4531 | 0.4323–0.4753 | — | 100% of 12 | 0.2335 | 0.2978 |
| SINGLES_RIDGE | C drug | 0.4750 | 0.4550–0.4968 | — | 100% of 12 | 0.2466 | 0.2757 |
| SINGLES_RIDGE | D dose | 0.4116 | 0.3902–0.4354 | — | 100% of 12 | 0.2360 | 0.3019 |
| ZERO | A k=0 | 0.4836 | 0.4172–0.5658 | 176.7407–239.7003 | 100% of 12 | 0.3141 | 0.0000 |
| ZERO | A k=2 | 0.4886 | 0.4217–0.5710 | 175.1184–237.1573 | 100% of 12 | 0.3135 | 0.0000 |
| ZERO | A k=5 | 0.4781 | 0.4193–0.5473 | 182.7041–238.5009 | 100% of 12 | 0.3097 | 0.0000 |
| ZERO | A k=10 | 0.4702 | 0.4160–0.5318 | 188.0251–240.3935 | 100% of 12 | 0.3137 | 0.0000 |
| ZERO | B combo | 0.4836 | 0.4172–0.5658 | — | 100% of 12 | 0.3141 | 0.0000 |
| ZERO | C drug | 0.4836 | 0.4172–0.5658 | — | 100% of 12 | 0.3141 | 0.0000 |
| ZERO | D dose | 0.4956 | 0.4289–0.5770 | — | 100% of 12 | 0.3259 | 0.0000 |
