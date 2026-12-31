# growth sealed holdout leaderboard

Architecture-exposed, gene-disjoint sealed refit holdout for the Opal-Bench growth track, named `growth-blind` through v2.1.0 (0 lab overlap, 0 gene overlap, 0 pair-key overlap, 0 spent/restricted lab overlap). The four held-out screens belonged to the historical clean16 pool used during architecture design, so the fitted weights are blind but the architecture choice was not. All 10 entrants are refitted from scratch on the 96,978-pair gene-purged training set (12 open-licence screens) and scored once on the 184,951-pair sealed holdout (`SPIDR25`, `CHYMERA20`, `SLC25`, `TANG22`; 2,135 held-out genes).

`Growth Score = 100 / geometric_mean(MSE / MSE_MID_uncalibrated at k = 5, 10, 20, 50)` (equal weight per screen, 20 SHA-256-seeded draws per budget). Higher is better; uncalibrated `MID` = 100.00. `k = 0` is reported separately as a zero-shot safety check.

- **Pre-registration SHA-256:** `a343fa6b16d14eb4e0a075c459e7ce18297a608a308def0f898f4a2b0e903524` (`2026-12-31T12:35:17+05:30`)
- **Splits SHA-256:** `b9dbb21281c8c4a05b49ca5f6bf9fc96aaac8719a04dc04db41e926f70b8e2cd`

| Rank | Entrant | Growth Score ↑ | Adapted GM ↓ | k=0 ↓ | k=5 ↓ | k=10 ↓ | k=20 ↓ | k=50 ↓ | Params | Gzip KB | Train CPU s | Score CPU s | Peak RAM (MiB) |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | OPAL_V2_GROWTH | 146.752 | 0.6814 | 0.9987 | 0.8217 | 0.7186 | 0.6428 | 0.5682 | 36,269 | 169.5 | 41.20 | 198.17 | 917.6 |
| 2 | MID | 136.040 | 0.7351 | 1.0000 | 0.9467 | 0.8074 | 0.6602 | 0.5785 | 6 | 0.0 | 0.00 | 2.53 | 37.9 |
| 3 | ADD | 132.716 | 0.7535 | 1.3654 | 1.0644 | 0.7935 | 0.6602 | 0.5781 | 6 | 0.0 | 0.00 | 2.36 | 37.9 |
| 4 | OPAL_V1_GROWTH | 127.803 | 0.7825 | 2.7786 | 1.1983 | 0.8156 | 0.6622 | 0.5792 | 16 | 0.2 | 0.02 | 3.02 | 40.2 |
| 5 | SINGLES_RIDGE | 127.593 | 0.7837 | 2.8077 | 1.2044 | 0.8166 | 0.6623 | 0.5792 | 12 | 0.1 | 0.02 | 3.25 | 40.2 |
| 6 | MIN | 124.416 | 0.8038 | 1.5802 | 1.1354 | 0.9041 | 0.6938 | 0.5860 | 6 | 0.0 | 0.00 | 2.27 | 37.9 |
| 7 | FS_LIN5_LAM | 113.822 | 0.8786 | 1.0000 | 1.5778 | 0.9295 | 0.6949 | 0.5846 | 6 | 0.0 | 0.00 | 2.17 | 37.9 |
| 8 | MAX_ABS | 111.128 | 0.8999 | 1.3717 | 1.1913 | 0.9975 | 0.7839 | 0.7039 | 6 | 0.0 | 0.00 | 2.48 | 40.2 |
| 9 | TRAIN_MEAN | 13.586 | 7.3605 | 30.7636 | 7.8657 | 7.4878 | 7.1877 | 6.9336 | 1 | 0.0 | 0.00 | 1.59 | 35.8 |
| 10 | ZERO | 7.288 | 13.7210 | 13.7227 | 13.7233 | 13.7194 | 13.7228 | 13.7184 | 0 | 0.0 | 0.00 | 1.47 | 35.8 |

Peak RAM here is Python allocation tracing (tracemalloc), with narrower coverage than process RSS.

## Per-screen breakdown

Ratios are against uncalibrated MID. The per-screen adapted score is 100 divided by the geometric mean of the four recorded adapted ratios.

| Entrant | Screen | Adapted screen score | k=0 | k=5 | k=10 | k=20 | k=50 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| OPAL_V2_GROWTH | SPIDR25 | 281.087 | 0.9949 | 0.5054 | 0.4077 | 0.3183 | 0.2442 |
| OPAL_V2_GROWTH | CHYMERA20 | 109.388 | 0.9825 | 0.9516 | 0.9284 | 0.8973 | 0.8810 |
| OPAL_V2_GROWTH | SLC25 | 115.365 | 1.0000 | 0.9144 | 0.8894 | 0.8473 | 0.8193 |
| OPAL_V2_GROWTH | TANG22 | 130.752 | 1.0176 | 1.0364 | 0.7920 | 0.7053 | 0.5910 |
| MID | SPIDR25 | 294.765 | 1.0000 | 0.4908 | 0.3943 | 0.2888 | 0.2370 |
| MID | CHYMERA20 | 85.572 | 1.0000 | 1.3802 | 1.3500 | 1.0656 | 0.9393 |
| MID | SLC25 | 107.878 | 1.0000 | 1.0690 | 0.9699 | 0.8832 | 0.8063 |
| MID | TANG22 | 125.872 | 1.0000 | 1.1093 | 0.8232 | 0.6990 | 0.6241 |
| ADD | SPIDR25 | 259.890 | 2.2092 | 0.7583 | 0.4294 | 0.2875 | 0.2341 |
| ADD | CHYMERA20 | 84.873 | 1.3066 | 1.4337 | 1.3494 | 1.0616 | 0.9383 |
| ADD | SLC25 | 108.811 | 0.9680 | 1.0710 | 0.9197 | 0.8820 | 0.8211 |
| ADD | TANG22 | 129.257 | 1.2440 | 1.1024 | 0.7440 | 0.7057 | 0.6189 |
| OPAL_V1_GROWTH | SPIDR25 | 257.785 | 1.4152 | 0.7735 | 0.4299 | 0.2900 | 0.2348 |
| OPAL_V1_GROWTH | CHYMERA20 | 84.328 | 0.9966 | 1.4819 | 1.3465 | 1.0563 | 0.9382 |
| OPAL_V1_GROWTH | SLC25 | 101.989 | 10.8138 | 1.2576 | 0.9990 | 0.8930 | 0.8238 |
| OPAL_V1_GROWTH | TANG22 | 120.332 | 3.9085 | 1.4305 | 0.7651 | 0.7029 | 0.6200 |
| SINGLES_RIDGE | SPIDR25 | 257.686 | 1.4055 | 0.7746 | 0.4300 | 0.2900 | 0.2348 |
| SINGLES_RIDGE | CHYMERA20 | 84.311 | 0.9960 | 1.4832 | 1.3465 | 1.0562 | 0.9382 |
| SINGLES_RIDGE | SLC25 | 101.601 | 11.0545 | 1.2708 | 1.0028 | 0.8938 | 0.8239 |
| SINGLES_RIDGE | TANG22 | 120.069 | 4.0159 | 1.4412 | 0.7661 | 0.7029 | 0.6200 |
| MIN | SPIDR25 | 305.458 | 0.4746 | 0.4260 | 0.3821 | 0.2932 | 0.2407 |
| MIN | CHYMERA20 | 85.671 | 1.0464 | 1.3592 | 1.3563 | 1.0709 | 0.9404 |
| MIN | SLC25 | 89.850 | 2.7402 | 1.5254 | 1.2226 | 1.0051 | 0.8186 |
| MIN | TANG22 | 101.906 | 4.5810 | 1.8822 | 1.0545 | 0.7342 | 0.6363 |
| FS_LIN5_LAM | SPIDR25 | 299.489 | 1.0000 | 0.4521 | 0.3861 | 0.2952 | 0.2413 |
| FS_LIN5_LAM | CHYMERA20 | 84.468 | 1.0000 | 1.4577 | 1.3530 | 1.0596 | 0.9399 |
| FS_LIN5_LAM | SLC25 | 67.612 | 1.0000 | 3.7483 | 1.5155 | 1.0416 | 0.8088 |
| FS_LIN5_LAM | TANG22 | 98.131 | 1.0000 | 2.5088 | 0.9431 | 0.7157 | 0.6368 |
| MAX_ABS | SPIDR25 | 314.139 | 0.4764 | 0.3951 | 0.3670 | 0.2792 | 0.2536 |
| MAX_ABS | CHYMERA20 | 83.072 | 1.1707 | 1.4769 | 1.3876 | 1.0757 | 0.9525 |
| MAX_ABS | SLC25 | 61.506 | 1.3875 | 1.7673 | 1.7064 | 1.5803 | 1.4663 |
| MAX_ABS | TANG22 | 95.019 | 4.5741 | 1.9528 | 1.1392 | 0.7956 | 0.6931 |
| TRAIN_MEAN | SPIDR25 | 29.285 | 18.2998 | 3.5967 | 3.4451 | 3.3816 | 3.2449 |
| TRAIN_MEAN | CHYMERA20 | 50.543 | 8.2351 | 2.1192 | 2.0469 | 1.9062 | 1.8532 |
| TRAIN_MEAN | SLC25 | 9.041 | 34.9588 | 11.5698 | 11.3227 | 10.7710 | 10.6052 |
| TRAIN_MEAN | TANG22 | 2.546 | 170.0112 | 43.4047 | 39.3710 | 38.4422 | 36.2412 |
| ZERO | SPIDR25 | 12.059 | 8.2923 | 8.2924 | 8.2923 | 8.2923 | 8.2924 |
| ZERO | CHYMERA20 | 21.847 | 4.5798 | 4.5779 | 4.5760 | 4.5788 | 4.5766 |
| ZERO | SLC25 | 9.506 | 10.5193 | 10.5201 | 10.5190 | 10.5197 | 10.5200 |
| ZERO | TANG22 | 1.127 | 88.7662 | 88.8106 | 88.7584 | 88.7864 | 88.7106 |

## Honest provenance notes

- `OPAL_V2_GROWTH` scores **146.752** on this blind 3-way disjoint holdout, **-10.694 points** below the historical post-hoc growth figure (`157.446`, commit `89583b1`), while ranking **#1 of 10** (+10.71 over calibrated `MID`, +14.04 over calibrated `ADD`, +18.95 over `OPAL_V1_GROWTH`, +19.16 over `SINGLES_RIDGE`) and preserving `k = 0` safety (`0.9987`).
- `OPAL_V2_GROWTH` is trained from scratch here using only its **17 bundled open-licence built-in features** (DepMap 24Q4 + STRING v12 / Ensembl Compara bundled priors + target `lo`/`hi`; 67 optional external features zero-filled) for 100% self-contained reproducibility.
- The 4 held-out screens were part of the historical `clean16` pool during Opal v2's architecture design, so while every weight, tree, and prior is 100% blind and 3-way disjoint, the architecture family `C8_HYB15_CANON10_B5X8_SAFEK0_CLEAN16` was fixed prior to this split.
- On `TANG22`, `OPAL_V2_GROWTH` slightly trails uncalibrated `MID` at `k = 0` (`1.0176`) and `k = 5` (`1.0364`) before beating it at `k = 10, 20, 50`.
- Regenerate and verify with `python tracks/growth/build_leaderboard.py --check`.
