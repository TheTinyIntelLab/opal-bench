<!-- SPDX-License-Identifier: GPL-3.0-only -->
# Opal-Bench v2.1 errata

The [published v2.0.0 tree](https://github.com/TheTinyIntelLab/opal-bench/tree/v2.0.0) preserves the prior boards, receipts, licence records and preregistrations. This amendment applies qualification to those sealed scores and records separate monitoring replays. The current release is v2.1.0.

## EmeraldBay qualification

ADD sums two noisy single-drug effects, so ZERO scores 208.30669452440466 despite its zero Pearson delta correlation. The revised listing floor requires a sealed score strictly above that exact ZERO value and positive Track A k = 0 Pearson delta correlation. The EmeraldBay board still lists all scores and descriptive ranks, with qualification shown separately. The v2.0.0 board listed all 12 remaining entrants without qualification labels. The prior-floor column reconstructs the v2.0.0 prospective numeric rule using score at least ZERO, Track A k = 0 MSE ratio at most 0.900 and its upper 95% bound below 1.

| Entrant | Frozen sealed score | Frozen A k=0 Pearson Δ | Prior prospective floor | v2.1 floor |
| --- | --- | --- | --- | --- |
| `CPA_STYLE` | 361.8765930943767 | 0.5984187927200822 | passed | qualified |
| `SINGLES_RIDGE` | 251.0359545046449 | 0.4024599569193421 | passed | qualified |
| `DEEPCE_MULTIDCP_STYLE` | 247.08152789669734 | 0.5928700436865678 | passed | qualified |
| `CHEMCPA_STYLE` | 244.0887943388087 | 0.565695663066783 | passed | qualified |
| `COMBOSC_STYLE` | 236.57672282496983 | 0.5372320644816234 | passed | qualified |
| `LOEWE_EXPR` | 232.98453467265867 | 0.26202639211568285 | passed | qualified |
| `OPAL_V1_EMERALDBAY` | 231.13824577837173 | 0.5403591343398204 | passed | qualified |
| `ZERO` | 208.30669452440466 | 0.0 | passed | below_emeraldbay_floor |
| `MID` | 200.14113024794386 | 0.26648170717284025 | below floor | below_emeraldbay_floor |
| `MAX_ABS` | 124.39887074672811 | 0.24047868134594408 | below floor | below_emeraldbay_floor |
| `BLISS_EXPR` | 101.13200680809864 | 0.2592837352310086 | below floor | below_emeraldbay_floor |
| `ADD` | 100.0 | 0.26648170717284597 | below floor | below_emeraldbay_floor |

The [v2.0.0 combined ranking](https://github.com/TheTinyIntelLab/opal-bench/blob/v2.0.0/tracks/combined_leaderboard.md) admitted seven complete rows, including grandfathered baselines. The new floor applies to every complete entry. The passing entries keep their prior qualification categories. Four previous ranks become unranked comparisons. Standalone-only rows remain incomplete for the combined board. The geometric means and their component values are unchanged. The rank column reads the v2.0.0 rank against the current board, which no longer lists the withdrawn unreleased entrant.

| Entrant | v2.0.0 status | v2.1 status | Rank old → new | Geometric mean |
| --- | --- | --- | --- | --- |
| Singles-ridge | grandfathered_baseline | grandfathered_baseline | 2 → 1 | 153.51141957962008 |
| Opal v1 | grandfathered_baseline | grandfathered_baseline | 3 → 2 | 150.9492064185611 |
| MID | grandfathered_baseline | below_emeraldbay_floor | 4 → unranked | 122.21095830746971 |
| MAX_ABS | grandfathered_baseline | below_emeraldbay_floor | 5 → unranked | 110.86074303620792 |
| ADD | grandfathered_baseline | below_emeraldbay_floor | 6 → unranked | 109.89400416338461 |
| ZERO | grandfathered_baseline | below_emeraldbay_floor | 7 → unranked | 32.01423826848589 |

## MAX_ABS tie-breaking

Use the single with larger absolute magnitude. For exact equal magnitudes use their arithmetic mean, so opposite-signed ties produce zero and same-sign ties retain the shared value. The rule applies before any few-shot calibration.

The growth track used the shipped pairs and scored every frozen screen and budget. Norman used the exact registered `norman_log2.npz` and replayed DEV and holdout with the full LOCO calculations. Neither input had an opposite-signed, nonzero magnitude tie in its evaluated pairs. Both tracks reproduced all recorded numeric score metrics exactly. EmeraldBay already used the symmetric rule. Its DEV and sealed reruns reproduced all seven prediction hashes in each receipt and all score metrics.

| Track | Split | Frozen MAX_ABS score | Replay MAX_ABS score |
| --- | --- | --- | --- |
| growth | sealed | 111.12828596174708 | 111.12828596174708 |
| norman-expression | dev | 82.56899009434595 | 82.56899009434595 |
| norman-expression | holdout | 98.5580952006534 | 98.5580952006534 |
| emeraldbay-chem | sealed | 124.39887074672811 | 124.39887074672811 |
| emeraldbay-chem | dev | 126.1130600645544 | 126.1130600645544 |

The growth track uses uncalibrated MID as its index denominator. Norman and EmeraldBay use ADD. The MAX_ABS combined comparison remains 110.86074303620792.

## EmeraldBay resource measurements

**v2.0.0 scope.** Fit CPU covered all Track A fits, infer ms per pair covered only Track A k = 0, and serialized size came from the first fitted model before adaptation. The 600-second cap used wall time. The resource columns on the original leaderboard and the frozen section of the report retain that scope.

**v2.1 replay scope.** Construction and fit include every A–D fold. Adaptation includes the per-draw clone and support fit. Inference includes scored queries across A–D and every evaluated budget. The symmetry probe and scoring overhead count toward overall process CPU, with the input setup and data hash checks outside the timed interval. The latency denominator counts every scored query, including repeated queries across draws and tracks. Footprint fields are the independent maxima over a single fitted or adapted instance, measured using the entrant's serialized inference representation. Adaptive baselines include the learned shift. Peak RSS is the worker high-water mark, including setup. The worker enforces 600 seconds of process CPU and 8,192 MiB peak RSS. Windows CPU accounting can round short stages to zero.

All 12 remaining entrants were remeasured on DEV and sealed using the matching registered matrix, locked splits and local handoff inputs. Each split used a fresh, single-thread Windows process under a 2 GiB job memory limit. The [machine-readable replay record](v2_1_replays.json) includes exact runtime versions, input hashes, resource values, and every changed numeric scoring metric. The 12 pre-seeding baseline receipts are missing their original bytes. The ledger retains those attempts and their known hashes, with no resource values filled in.

Resource comparisons below read frozen → replay where both measurements exist, with new-only fields listed directly. Timings describe different workloads on different runtimes. In particular, the raw latency differences cannot establish a speedup or regression. All replayed EmeraldBay runs were within the new caps.

### Sealed timings

| Entrant | Construct CPU s | Fit CPU s | Adapt CPU s | Infer CPU s | Infer ms/pair | Replay queries | Total CPU s | Wall s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ADD | 0.0 | 0.0 → 0.0 | 4.109375 | 0.015625 | 0.0161 → 0.005375 | 2907 | 4.78125 | 0.191 → 4.783973 |
| BLISS_EXPR | 0.0 | 0.0314 → 0.46875 | 4.046875 | 0.03125 | 0.0125 → 0.01075 | 2907 | 5.484375 | 0.613 → 5.481456 |
| CHEMCPA_STYLE | 0.0 | 0.2307 → 1.734375 | 4.125 | 0.234375 | 0.0173 → 0.080624 | 2907 | 7.65625 | 2.759 → 7.667833 |
| COMBOSC_STYLE | 0.0 | 0.8974 → 14.515625 | 3.921875 | 0.28125 | 0.0129 → 0.096749 | 2907 | 20.25 | 15.379 → 21.163026 |
| CPA_STYLE | 0.0 | 0.4368 → 4.765625 | 4.25 | 0.03125 | 0.0141 → 0.01075 | 2907 | 11.03125 | 5.187 → 11.115145 |
| DEEPCE_MULTIDCP_STYLE | 0.0 | 0.3996 → 4.671875 | 4.078125 | 0.28125 | 0.0194 → 0.096749 | 2907 | 10.9375 | 5.019 → 11.11807 |
| LOEWE_EXPR | 0.0 | 0.0693 → 0.28125 | 3.96875 | 0.09375 | 0.0144 → 0.03225 | 2907 | 5.234375 | 0.605 → 5.239363 |
| MAX_ABS | 0.0 | 0.0 → 0.0 | 4.0 | 0.0625 | 0.0346 → 0.0215 | 2907 | 4.734375 | 0.222 → 4.734813 |
| MID | 0.0 | 0.0 → 0.0 | 4.125 | 0.015625 | 0.0179 → 0.005375 | 2907 | 5.15625 | 0.186 → 5.160048 |
| OPAL_V1_EMERALDBAY | 0.0 | 0.1282 → 2.0 | 6.84375 | 1.625 | 0.0988 → 0.558996 | 2907 | 56.5625 | 3.059 → 59.058305 |
| SINGLES_RIDGE | 0.0 | 0.0504 → 0.515625 | 4.109375 | 0.078125 | 0.0114 → 0.026875 | 2907 | 5.46875 | 1.148 → 5.457745 |
| ZERO | 0.0 | 0.0 → 0.0 | 3.84375 | 0.0 | 0.0004 → 0.0 | 2907 | 4.65625 | 0.172 → 4.657243 |

### Sealed footprint

| Entrant | Parameters | Raw bytes | Gzip bytes | Peak RSS MiB | Pair-order max difference |
| --- | --- | --- | --- | --- | --- |
| ADD | 0 → 0 | 0 → 0 | 0 → 0 | 304.65 → 349.57 | 0.0 → 0.0 |
| BLISS_EXPR | 1 → 1 | 4 → 4 | 24 → 24 | 304.66 → 349.72 | 0.0 → 0.0 |
| CHEMCPA_STYLE | 39192 → 40216 | 156768 → 164960 | 143982 → 152342 | 320.73 → 365.62 | 0.0 → 0.0 |
| COMBOSC_STYLE | 35872 → 36896 | 143488 → 151680 | 133468 → 141971 | 393.85 → 433.78 | 0.0 → 0.0 |
| CPA_STYLE | 51744 → 52768 | 206976 → 215168 | 192692 → 201216 | 322.68 → 370.7 | 0.0 → 0.0 |
| DEEPCE_MULTIDCP_STYLE | 61528 → 62552 | 246112 → 254304 | 227147 → 235835 | 328.02 → 378.22 | 0.0 → 0.0 |
| LOEWE_EXPR | 2 → 2 | 8 → 8 | 28 → 28 | 305.52 → 349.75 | 0.0 → 0.0 |
| MAX_ABS | 0 → 0 | 0 → 0 | 0 → 0 | 304.77 → 350.02 | 0.0 → 0.0 |
| MID | 0 → 0 | 0 → 0 | 0 → 0 | 294.18 → 350.08 | 0.0 → 0.0 |
| OPAL_V1_EMERALDBAY | 1864704 → 1864704 | 7458816 → 7458816 | 6918128 → 6939626 | 336.82 → 403.17 | 0.0 → 0.0 |
| SINGLES_RIDGE | 3072 → 4096 | 12288 → 20480 | 11478 → 19586 | 305.57 → 350.25 | 0.0 → 0.0 |
| ZERO | 0 → 0 | 0 → 0 | 0 → 0 | 298.53 → 349.31 | 0.0 → 0.0 |

### DEV timings

| Entrant | Construct CPU s | Fit CPU s | Adapt CPU s | Infer CPU s | Infer ms/pair | Replay queries | Total CPU s | Wall s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ADD | 0.0 | 0.0 → 0.0 | 15.84375 | 0.15625 | 0.0187 → 0.01776 | 8798 | 19.203125 | 1.137 → 19.783495 |
| BLISS_EXPR | 0.0 | 0.0872 → 2.515625 | 15.328125 | 0.25 | 0.012 → 0.028416 | 8798 | 21.1875 | 1.576 → 21.961011 |
| CHEMCPA_STYLE | 0.0 | 0.7019 → 14.46875 | 16.84375 | 0.84375 | 0.0173 → 0.095902 | 8798 | 37.75 | 11.583 → 39.433472 |
| COMBOSC_STYLE | 0.0 | 4.7548 → 77.296875 | 16.765625 | 0.71875 | 0.0139 → 0.081695 | 8798 | 100.890625 | 70.829 → 105.48004 |
| CPA_STYLE | 0.0 | 1.2378 → 27.15625 | 16.21875 | 0.328125 | 0.0185 → 0.037295 | 8798 | 50.8125 | 18.527 → 51.588007 |
| DEEPCE_MULTIDCP_STYLE | 0.0 | 1.2364 → 27.40625 | 16.484375 | 0.875 | 0.0212 → 0.099454 | 8798 | 51.953125 | 18.792 → 52.813628 |
| LOEWE_EXPR | 0.0 | 0.1033 → 1.890625 | 16.484375 | 0.671875 | 0.0118 → 0.076367 | 8798 | 22.25 | 2.08 → 22.657182 |
| MAX_ABS | 0.0 | 0.0 → 0.0 | 17.0 | 0.15625 | 0.0338 → 0.01776 | 8798 | 20.21875 | 1.102 → 20.776456 |
| MID | 0.0 | 0.0 → 0.0 | 15.390625 | 0.078125 | 0.0169 → 0.00888 | 8798 | 18.5625 | 0.735 → 18.782563 |
| OPAL_V1_EMERALDBAY | 0.0 | 0.4113 → 9.4375 | 21.859375 | 4.03125 | 0.1038 → 0.458201 | 8798 | 167.640625 | 9.09 → 171.992873 |
| SINGLES_RIDGE | 0.0 | 0.2336 → 6.078125 | 16.5625 | 0.71875 | 0.015 → 0.081695 | 8798 | 26.8125 | 5.052 → 27.4103 |
| ZERO | 0.0 | 0.0 → 0.0 | 16.09375 | 0.03125 | 0.0005 → 0.003552 | 8798 | 19.1875 | 0.811 → 19.401404 |

### DEV footprint

| Entrant | Parameters | Raw bytes | Gzip bytes | Peak RSS MiB | Pair-order max difference |
| --- | --- | --- | --- | --- | --- |
| ADD | 0 → 0 | 0 → 0 | 0 → 0 | 455.04 → 500.61 | 0.0 → 0.0 |
| BLISS_EXPR | 1 → 1 | 4 → 4 | 24 → 24 | 451.76 → 499.97 | 0.0 → 0.0 |
| CHEMCPA_STYLE | 39192 → 40216 | 156768 → 164960 | 143971 → 152393 | 464.18 → 503.59 | 0.0 → 0.0 |
| COMBOSC_STYLE | 35872 → 36896 | 143488 → 151680 | 133479 → 142035 | 475.87 → 507.59 | 0.0 → 0.0 |
| CPA_STYLE | 51744 → 52768 | 206976 → 215168 | 192647 → 201257 | 467.45 → 508.25 | 0.0 → 0.0 |
| DEEPCE_MULTIDCP_STYLE | 61528 → 62552 | 246112 → 254304 | 227109 → 235899 | 468.15 → 507.52 | 0.0 → 0.0 |
| LOEWE_EXPR | 2 → 2 | 8 → 8 | 28 → 28 | 452.53 → 501.41 | 0.0 → 0.0 |
| MAX_ABS | 0 → 0 | 0 → 0 | 0 → 0 | 452.09 → 499.18 | 0.0 → 0.0 |
| MID | 0 → 0 | 0 → 0 | 0 → 0 | 452.14 → 498.22 | 0.0 → 0.0 |
| OPAL_V1_EMERALDBAY | 1560576 → 1560576 | 6242304 → 6242304 | 5789380 → 5806992 | 472.39 → 525.77 | 0.0 → 0.0 |
| SINGLES_RIDGE | 3072 → 4096 | 12288 → 20480 | 11515 → 19607 | 455.82 → 499.71 | 0.0 → 0.0 |
| ZERO | 0 → 0 | 0 → 0 | 0 → 0 | 436.29 → 498.01 | 0.0 → 0.0 |

### Replay scores and prediction checks

The following EmeraldBay replays differed in headline score, prediction bytes, or both. The original receipt and replay values are both retained. The frozen receipts lack a full lock of the original fit environment, and the replays ran with the Windows numerical stack recorded in the evidence. The [numerical drift findings](#numerical-drift-findings) describe the mechanisms identified for the replay differences, and the DeepCE frozen-versus-replay gap remains unexplained. The qualification and combined tables continue to use the frozen scores. The full-scope replays are monitoring measurements on a retired cohort.

| Entrant | Split | Frozen score | Replay score | Prediction hashes matched |
| --- | --- | --- | --- | --- |
| `CHEMCPA_STYLE` | sealed | 244.0887943388087 | 244.08879559059858 | 0/7 |
| `COMBOSC_STYLE` | sealed | 236.57672282496983 | 236.57672282496978 | 0/7 |
| `CPA_STYLE` | sealed | 361.8765930943767 | 361.8765930943767 | 0/7 |
| `DEEPCE_MULTIDCP_STYLE` | sealed | 247.08152789669734 | 247.10747092835527 | 0/7 |
| `LOEWE_EXPR` | sealed | 232.98453467265867 | 232.98453467265858 | 0/7 |
| `OPAL_V1_EMERALDBAY` | sealed | 231.13824577837173 | 231.14987151176248 | 0/7 |
| `SINGLES_RIDGE` | sealed | 251.0359545046449 | 251.03595450464488 | 0/7 |
| `CHEMCPA_STYLE` | dev | 218.91033892999025 | 218.91033985337967 | 0/7 |
| `COMBOSC_STYLE` | dev | 213.68113360387508 | 213.68113360387503 | 0/7 |
| `CPA_STYLE` | dev | 346.58298340576846 | 346.5829834057685 | 0/7 |
| `DEEPCE_MULTIDCP_STYLE` | dev | 220.86210158392782 | 221.14315660860663 | 0/7 |
| `LOEWE_EXPR` | dev | 241.526576893072 | 241.52657689307202 | 0/7 |
| `OPAL_V1_EMERALDBAY` | dev | 207.02883663506873 | 207.0391169160996 | 0/7 |
| `SINGLES_RIDGE` | dev | 243.4822902399112 | 243.48229023991126 | 0/7 |

## EmeraldBay footprint undercount

**Found 1 January 2027, after the cross-track round was published.** Two of the seven
cross-track entrants omitted a learned array from their footprint map, so their published
parameter counts and serialized sizes understate the model.

`CPABiolordBaseline.predict` divides by `self.scale` and `GearsLiteBaseline.predict`
divides by `self.H_scale` (`emeraldbay-chem/baselines.py`). Both are fitted from training
data with `np.std`, and both are part of the inference state that
`emeraldbay-chem/harness.py` requires a footprint to cover. Neither footprint map listed
them, so each entrant omitted exactly 20 learned values and the 80 raw bytes that hold
them. No other entrant is affected; the remaining five cross-track footprints already
listed every array `predict` reads.

**The footprint maps are corrected for future runs.** Under the immutability rule in
[`VERSIONING.md`](../VERSIONING.md) the sealed receipt bytes are unchanged, so the
leaderboards and the benchmark report continue to show the frozen receipt values. The
[machine-readable correction record](emeraldbay_footprint_corrections.json) is the
successor record and carries the prior receipt hashes, both footprints in full, and the
prediction hashes. `tools/audit_benchmark.py` checks it against those receipts on every run,
so the record cannot drift away from the bytes it corrects.

A sealed replay under the corrected code confirms that nothing but the footprint moves.
Both published scores and all seven prediction hashes per entrant are bit-identical, so
no score, ratio, interval, rank or qualification status changes:

| Entrant | Sealed score | Prediction hashes | Parameters | Raw bytes | Gzip bytes |
| --- | --- | --- | ---: | ---: | ---: |
| `CPA_BIOLORD_CPU` | 199.6165030901963 unchanged | 7/7 unchanged | 23,124 → 23,144 | 96,592 → 96,672 | 90,355 → 90,432 |
| `GEARS_LITE_CPU` | 185.3621094926658 unchanged | 7/7 unchanged | 23,676 → 23,696 | 98,800 → 98,880 | 92,444 → 92,524 |

The undercount is 0.09% of the parameter count for both. Neither entrant is near a
resource cap, and both sit below the EmeraldBay qualification floor on score, so the
correction moves no listing decision.

The replay ran on a different runtime from the v2.1 replays above (Python 3.12.7,
NumPy 2.6.0), recorded in the correction record. Its timings therefore describe a
different runtime and cannot be read against the frozen timings as a speedup or
regression.

## Numerical drift findings

Follow-up runs compared fits across BLAS kernels and platforms to explain the replay differences above. No finding changes a published score, frozen receipt or leaderboard value.

| Entrant | Split | Frozen score | Replay score |
| --- | --- | --- | --- |
| `DEEPCE_MULTIDCP_STYLE` | sealed | 247.08152789669734 | 247.10747092835527 |
| `DEEPCE_MULTIDCP_STYLE` | dev | 220.86210158392782 | 221.14315660860663 |
| `OPAL_V1_EMERALDBAY` | sealed | 231.13824577837173 | 231.14987151176248 |
| `OPAL_V1_EMERALDBAY` | dev | 207.02883663506873 | 207.0391169160996 |

**Opal v1.** The kernel bandwidth is the median of pairwise distances, taken over the computed distances above zero. Distances between identical contexts are mathematically zero, but roundoff can leave some of them small and positive, and different BLAS kernels count different numbers of these roundoff-sized distances, which moves the median. Switching BLAS changed the number of positive roundoff distances on the first sealed fit from 3,179 to 3,755. Restoring only the Windows bandwidths restored the Windows replay within 7e-12 on both splits. Bandwidths inferred from the frozen sealed zero-shot MSE and Pearson correlation recovered the other frozen zero-shot metrics and all three few-shot budgets within 4.1e-14, and those inferred bandwidths matched candidate medians. The frozen receipts did not record the bandwidths, so this evidence comes from the bandwidths inferred on the sealed split.

**DeepCE.** SVD coordinates feed a fixed random layer. An SVD is defined only up to the sign of each singular vector pair, so equivalent sign choices produce a different model. Copying only the Linux SVD signs into the Windows fit reproduced the Linux headline scores within 1.2e-13 on both splits.

**The DeepCE frozen-versus-replay gap is unexplained.** The receipts never stored the fitted bases or the numerical environment. No tested environment reproduced the frozen DeepCE scores or matched their prediction hashes. The sign mechanism explains the difference between the Linux and Windows replays. It is not proven to be the cause of the historical gap between the frozen scores and the replays.

**Small drift.** The remaining replay differences are ordinary numerical variation. ChemCPA's chemical SVD precision accounts for the larger difference in that group: ChemCPA differed by 1.25e-6 on sealed and 9.23e-7 on DEV. The `COMBOSC_STYLE`, `CPA_STYLE`, `LOEWE_EXPR` and `SINGLES_RIDGE` headline differences were 8.6e-14 or less.

### Prevention in v2.1

These changes do not move any score.

- Every scorer pins all BLAS and OpenMP thread variables to one thread before NumPy, SciPy or pandas load, in the scoring process and in each worker it launches.
- New receipts add a `numerical_environment` record of the requested and effective thread counts, Python and dependency versions and builds, BLAS/LAPACK backend, CPU dispatch and platform. The [receipt schema](../schemas/receipt.schema.json) defines it. It is optional for schema `1.0.0`, so frozen receipts remain valid and byte-identical, and required from schema `1.1.0`. The benchmark audit rejects any track receipt that lacks the record unless the ledger or handoff manifest verifies its bytes as a frozen receipt.
- The [benchmark specification](../BENCHMARK_SPEC.md#numerical-reproduction) keeps exact hashes as the requirement in the reference environment and states a separate, provisional cross-platform tolerance.

### Pending score-moving fixes

The following fixes would remove these sources of drift. They change scores, so v2.1 does not implement them. They are pending a future release with a full re-score of the affected tracks under a new protocol revision.

- **DeepCE sign invariance.** Fix the sign of each SVD component before the coordinates reach the fixed random layer, so equivalent decompositions give the same model.
- **Opal v1 bandwidth.** Exclude the mathematically zero distances between identical contexts from the median used as the kernel bandwidth by identifying those pairs directly, instead of keeping every computed distance above zero, so roundoff-sized distances no longer move it.

## External-asset provenance

The validator and benchmark audit report mechanical status and external-asset provenance separately. A declaration with no external assets reports `not_applicable`. Any declared assets report `pending_review` after mechanical success, regardless of format. Maintainers record a separate `cleared` or `rejected` decision against the exact reviewed manifest and asset hashes before an external-asset entry can qualify. See the [submission contract](../SUBMISSIONS.md#scorer-isolation-and-provenance-clearance).
