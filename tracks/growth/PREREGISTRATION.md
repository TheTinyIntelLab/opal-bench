# Pre-registration — growth-blind sealed holdout track

**Status:** Pre-registered before any entrant is fitted or scored on the sealed holdout.
**Track:** `growth-blind` (fresh blind holdout for the Opal-Bench growth track).
**Licence:** GPL-3.0-only (code and exported artifacts); 100% open-licence data (see `DATA_LICENSES.md`).

## 1. Purpose

Opal v2's historical growth score (`157.446`, commit `89583b1`) was post-hoc: the authors had already seen the locked test and `SHEN26` holdouts, and commit `fa6cddc` removed it from the growth post-hoc table. Consequently, Opal v2 could not receive an official combined Opal-Bench rank.

This pre-registration locks a **fresh, blind, 3-way disjoint sealed holdout** constructed from the 16 open-licence screens in `data/redistributable/bench_pairs.csv.gz` (excluding all spent holdouts `BURGOLD25`, `SHEN26` and all restricted labs). Every entrant is refitted from scratch on the gene-purged training set with zero peeking at the sealed holdout.

## 2. Sealed split definition (3-way disjointness)

- **Selection rule:** Deterministic SHA-256 stratified selection (`sha256("opal-growth-blind-v1:" + lab)`, no cherry-picking, no `hash()`):
  - 1 CRISPRi screen from `{HORLBECK18, SPIDR25}` -> `SPIDR25` (149,878 pairs, CC BY 4.0).
  - 1 Cas12a/hybrid screen from `{CHYMERA20, DEDE20, IN4MER24}` -> `CHYMERA20` (686 pairs, GEO open).
  - 2 Cas9 screens with >= 1,000 pairs -> `SLC25` (33,162 pairs, CC BY 4.0) and `TANG22` (1,225 pairs, GPL-3.0+).
- **Strict gene-disjoint purge on training:** Every pair `(a, b)` in the 12 training screens whose gene `a` OR gene `b` appears anywhere in the 4 held-out screens (2,135 unique held-out genes) is removed before any entrant is trained.
- **Resulting sizes:**
  - **Training set:** 96,978 pairs across 12 training screens, 6,462 unique genes (35,800 pairs purged).
  - **Sealed holdout:** 184,951 pairs across 4 unseen screens, 2,135 unique genes.
- **Hard disjointness invariants** (verified programmatically in `splits.json`):
  - `lab_overlap == 0`
  - `gene_overlap == 0`
  - `pair_key_overlap == 0`
  - `spent_or_restricted_overlap == 0`

## 3. Metric, anchor, budgets, and seeding

- **Anchor:** Uncalibrated `MID` (`min(sa, sb) + 0.5 * max(sa, sb)`) = **100.00**, matching the existing Opal-Bench growth track convention.
- **Few-shot budgets:** `k in {5, 10, 20, 50}`, 20 random draws per `(screen, k)`. Calibration pairs are excluded from evaluation.
- **Zero-shot safety check:** `k = 0` (1 draw, full screen) is scored and reported in receipts and leaderboard tables as a safety check, not averaged into the adapted headline score (matching the existing growth track's `Opal-Bench score` formula).
- **Deterministic SHA-256 seeding:** `seed(lab, k, r) = int.from_bytes(sha256(f"opal-growth-blind-v1|{lab}|{k}|{r}").digest()[:8], "little")`. Python `hash()` is forbidden. Every headline score must reproduce bit-for-bit across separate processes with different `PYTHONHASHSEED` values.
- **Aggregation:**
  - Per draw: `log_ratio = log(MSE_model / MSE_MID_uncalibrated)`.
  - Per `(screen, k)`: `ratio(screen, k) = exp(mean_r log_ratio)`.
  - Per `k`: `ratio(k) = exp(mean_screen log(ratio(screen, k)))` (equal weight per screen).
  - **Headline score:** `growth_blind_score = 100 / geometric_mean(ratio(5), ratio(10), ratio(20), ratio(50))`. Higher is better.
- **Symmetry check:** For every entrant, verify pair-order invariance `max |pred(a, b) - pred(b, a)|` on a deterministic sample of evaluation pairs.

## 4. Exact entrant list (all refitted from scratch on the 96,978-pair gene-purged training set)

1. `OPAL_V2_GROWTH` — Opal v2 (`C8_HYB15_CANON10_B5X8_SAFEK0_CLEAN16` recipe: 7-member epistasis ensemble `3x LightGBM-L2 + 2x HistGradientBoosting + 2x LightGBM-ExtraTrees` + 9-block robust hierarchical empirical-Bayes calibrator), refitted from scratch via `opal/tools/train_c8.py`'s exact recipe using ONLY the **17 bundled open-licence built-in features** (DepMap 24Q4 + STRING/Ensembl bundled priors + target `lo`/`hi`, 67 optional external columns zero-filled).
2. `OPAL_V1_GROWTH` — Opal v1 growth (`GrowthReference` calibrated single/main-effect ridge model from `opal_research-1.0.0`, `opal/models/fitness.py`: `sa + sb + mean + ridge([sa+sb, |sa-sb|, sa*sb], alpha=100)` with lab-balanced weights; node incidence terms are identically 0 on strictly unseen genes), adapted with the growth track's standard 6-feature `+ k-shot` residual ridge (`GrowthPredictor`, `lam=0.1`).
3. `SINGLES_RIDGE` — Exact `Singles-ridge` from `opal-bench/src/external/singles_ridge` (`MID + X6 @ ridge(lam=10.0)` with lab-balanced weights + `GrowthPredictor` `+ k-shot` residual ridge).
4. `FS_LIN5_LAM` — Exact `FS_LIN5_lam` from `opal-bench/src/fewshot.py` (6-feature ridge `lam=0.1` fitted directly on the `k` calibration pairs; falls back to `MID` at `k=0`).
5. `ADD` — `sa + sb` with standard `GrowthPredictor` `+ k-shot` residual ridge (matching calibrated `ADD` on the existing growth track).
6. `MID` — `lo + 0.5 * hi` with standard `GrowthPredictor` `+ k-shot` residual ridge (matching calibrated `MID` on the existing growth track; uncalibrated `MID` is the 100.00 anchor).
7. `MIN` — `min(sa, sb)` with standard `GrowthPredictor` `+ k-shot` residual ridge.
8. `MAX_ABS` — `sa if |sa| >= |sb| else sb` with standard `GrowthPredictor` `+ k-shot` residual ridge.
9. `ZERO` — Constant `0.0` (uncalibrated predict-nothing baseline; no `+ k-shot` regression so it does not collapse into `FS_LIN5_lam`).
10. `TRAIN_MEAN` — Constant mean baseline (lab-balanced training mean `y` at `k=0`; mean of the `k` calibration labels `mean(cal.y)` at `k>0`; uncalibrated).

## 5. Confirm-only, promotion, ranking, and honest claim rules

- **Confirm-only:** The sealed holdout is touched **exactly once per entrant**. No hyperparameter, feature, or calibration choice may be altered after scoring begins. Every evaluation is logged in `SPENT_HOLDOUT_LEDGER.json`.
- **Ranking rule:** All 10 entrants are ranked by `growth_blind_score` (descending). Ties share a rank.
- **Combined Opal-Bench eligibility:** Entrants with sealed scores on all three tracks (`growth-blind`, `norman-expression`, `emeraldbay-chem`) receive an official combined Opal-Bench score `(g * n * e) ** (1/3)`.
- **Honest disclosure rule:** Whatever `OPAL_V2_GROWTH` scores is reported verbatim without softening or re-running. All reports must explicitly disclose two caveats:
  1. The 4 held-out screens were part of the historical `clean16` pool during Opal v2's architecture design, so while every weight, tree, and prior is 100% blind and 3-way disjoint (screen-, gene-, and pair-disjoint), the architecture family `C8_HYB15_CANON10_B5X8_SAFEK0_CLEAN16` was fixed prior to this split.
  2. `OPAL_V2_GROWTH` is refitted from scratch using only its 17 bundled open-licence built-in features (no external 67-feature cache) for 100% self-contained reproducibility.
