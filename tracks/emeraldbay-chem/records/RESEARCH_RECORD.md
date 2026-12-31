# Research Record — Opal v2 EmeraldBay (`emeraldbay-chem`)

All architecture design, featurisation, and hyperparameter selection was performed strictly on the 36-context **DEV 6-fold CV** split. The 12-context **SEALED** holdout was evaluated **once** (confirm-only) and logged in `records/SPENT_HOLDOUT_LEDGER.json`.

## Summary of Named Research Cycles (DEV 6-fold CV, 1,024 genes)

| Cycle / Candidate | Headline Score | A(k=0) | A(k=10) | B (combo) | C (drug) | D (dose) | Top-50 DE MSE | Pearson r | Params | Gzipped | Diagnosis / Decision |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| *Baseline: `ADD`* | 100.00 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.4184 | 0.2552 | 0 | 0.0 KB | Weak anchor: doubles DMSO vehicle variance. |
| *Baseline: `ZERO`* | 221.50 | 0.4519 | 0.4541 | 0.4519 | 0.4519 | 0.4595 | 0.3089 | 0.0000 | 0 | 0.0 KB | Beats raw `ADD` and `MID` on all-gene MSE. |
| *Baseline: `LOEWE_EXPR`* | 241.60 | 0.4131 | 0.4145 | 0.4155 | 0.4167 | 0.4102 | 0.2728 | 0.2522 | 2 | 0.0 KB | Strongest simple baseline on B/C/D. |
| *Baseline: `OPAL_V1_EMERALDBAY`* | 207.23 | 0.4846 | 0.4789 | 0.7351 | 0.7991 | 0.7445 | 0.1277 | 0.4970 | 1,560,576 | 5,653.7 KB | Overfits with `alpha=0.01`; leaks 992 noisy raw `yA+yB` dims. |
| *Frontier: `CPA_STYLE`* | 346.22 | 0.3019 | 0.2792 | 0.5518 | 0.6100 | 0.4700 | 0.1450 | 0.5628 | 51,744 | 188.1 KB | Best frontier overall; fails on B/C and blurs top-50 DE peaks. |
| *Frontier: `DEEPCE_MULTIDCP`* | 221.70 | 0.4725 | 0.4273 | 0.8436 | 0.9185 | 0.7047 | 0.0925 | 0.5547 | 61,528 | 221.8 KB | Best frontier top-50 DE, but leaks raw `yA+yB` noise & blows up on B/C. |
| **C1A** `ShrunkSymmSingle` | 271.68 | 0.3686 | 0.3693 | 0.4114 | 0.4222 | 0.3952 | 0.2157 | 0.4055 | 5,120 | 18.3 KB | Universal gene-wise physics beats `LOEWE` on B & D. |
| **C1B** `SVDDenoised_r32` | 348.86 | 0.2882 | 0.2850 | 0.5101 | 0.5384 | 0.4723 | 0.1280 | 0.6067 | 38,016 | 138.1 KB | Beats `CPA` on Track A, but unrestricted latent `W` hurts B/C. |
| **C2A** `CrossCtxGain_wPair` | 394.28 | 0.2552 | 0.2519 | 0.5717 | 0.6222 | 0.5036 | 0.1031 | 0.6645 | 51,936 | 189.1 KB | Huge Track A jump (+48 Score) via 1,024-gene projection gain denoising; still hurts B/C/D. |
| **C3B** `CrossCtx_Phys` | — | 0.3667 | — | 0.4139 | 0.4255 | 0.3948 | 0.2162 | 0.4078 | 31,272 | 113.4 KB | Clean universal Stage 1 backbone. |
| **C3C** `Phys_GatedSynergy` (`bw=0.65`) | — | 0.2374 | — | 0.5325 | 0.5762 | 0.4656 | 0.0874 | 0.6954 | 68,660 | 248.5 KB | **Negative on B/C/D:** `gate_bw=0.65` too wide; residual still fires on unseen drugs. |
| **C3C** `Phys_TightGate` (`bw=0.25`) | — | 0.2374 | — | 0.4254 | 0.4369 | 0.4598 | 0.0874 | 0.6954 | 68,660 | 248.5 KB | Tighter chem gate rescues B/C with zero Track A loss; Track D still needs dose gate. |
| **C3D** `Phys_GatedKernel` | — | 0.2482 | — | 0.4293 | 0.4409 | 0.4375 | 0.1090 | 0.6747 | 107,684 | 366.0 KB | Principled v2 kernel fixes Opal v1, but larger & slightly behind FiLM ridge. |
| **C3E** `Phys_LGBM` | — | — | — | — | — | — | — | — | — | — | **Negative (stopped):** 16 LightGBM trees x 114 folds too slow for single-thread CPU budget. |
| **C4** `SharedBasis_r28` | 390.45 | 0.2564 | 0.2545 | 0.4116 | 0.4231 | 0.4080 | 0.1021 | 0.6531 | 50,636 | 183.2 KB | **Negative:** Sharing `Us` and `Ur` loses 31.5 Score points — synergy subspace != single subspace. |
| **C4** `HybridKernel03` | 425.43 | 0.2354 | 0.2330 | 0.4125 | 0.4240 | 0.4128 | 0.0880 | 0.6983 | 134,656 | 445.7 KB | +3.5 Score over FiLM ridge, but doubles params/size. |
| **C5** `FS_DualU_Affine` (`tau=3`) | 428.44 | 0.2374 | 0.2247 | 0.4123 | 0.4239 | 0.4186 | 0.0875 | 0.6957 | 70,140 | 254.2 KB | Strong `k=10` gain, but `tau=3` caused tiny `+0.0002` bump at `k=2`. |
| **C6D** `Full_24x24_Tight` | 433.54 | 0.2374 | 0.2238 | 0.4079 | 0.4192 | 0.3900 | 0.0881 | 0.6955 | 70,140 | 254.1 KB | Tight dose gate (`0.25`) + `fs_tau=8, fs_gain_tau=16` gives monotonic few-shot & beats all on B & D. |
| **C7C** `24x24_lam200_FP16` (**Champion**) | **428.99** | **0.2375** | **0.2290** | **0.4052** | **0.4145** | **0.3896** | **0.0888** | **0.6947** | **70,140** | **125.3 KB** | **Selected on DEV:** beats every baseline & frontier on ALL 4 tracks (A, B, C, D), top-50 DE, & Pearson r, at 125.3 KB gz (zero FP16 loss). |

## Post-Confirmation Reproducibility Fix (2026-12-31, IST)

During independent verification via `release/REPRODUCE.py`, we caught a seeding defect in `bench/harness.py`: `_deterministic_fewshot_splits()` originally seeded the few-shot context draws using Python's built-in `hash(context)`, which varies across interpreter processes with `PYTHONHASHSEED`. Zero-shot Track A (`k = 0`) and Tracks B, C, and D were unaffected and already reproduced bit-for-bit, but the few-shot budgets (`k = 2, 5, 10`) — and therefore the headline `emeraldbay_chem_score` — shifted slightly across fresh processes (e.g. `460.45` vs `462.29`).

**Fix applied (without altering any pre-registered gate, split, model, or weights):**
1. Replaced `abs(hash(ctx_records[0]["context"])) % 100000` in `bench/harness.py` with a deterministic SHA-256 seed: `int.from_bytes(hashlib.sha256(ctx_records[0]["context"].encode("utf-8")).digest()[:8], "big")`.
2. Moved single-thread BLAS environment guards (`OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, `MKL_NUM_THREADS=1`, `NUMEXPR_NUM_THREADS=1`) before `import numpy` in `release/confirm_sealed.py` so direct runs match the isolated worker bit-for-bit.
3. Tightened `release/REPRODUCE.py` to require `abs(repro_score - receipt_score) < 1e-10`.
4. Re-ran all 12 registered baselines (dev + sealed) and `release/confirm_sealed.py`, and verified `release/REPRODUCE.py` passes bit-for-bit across `PYTHONHASHSEED=1` and `PYTHONHASHSEED=42`.

**Corrected stable sealed results (SHA-256 seeded, bit-for-bit reproducible):**
- **Opal v2 EmeraldBay:** **458.64** (previously 460.45; DEV = 430.63; all 4 pre-registered gates PASS, Verdict: **PROMOTE**, #1 of 13; Track A `k=0` = `0.2278`, `k=2` = `0.2242`, `k=5` = `0.2160`, `k=10` = `0.2049`; Track B = `0.4202`, Track C = `0.4300`, Track D = `0.4096`; secondary 2,048-gene sealed score = `411.38`).
- **Best frontier baseline (`CPA_STYLE`):** **361.88** (previously 358.75).
- **Simple baselines:** `SINGLES_RIDGE` **251.04** (was 249.54), `DEEPCE_MULTIDCP_STYLE` **247.08** (was 248.74), `CHEMCPA_STYLE` **244.09** (was 244.92), `COMBOSC_STYLE` **236.58** (was 237.40), `LOEWE_EXPR` **232.98** (was 231.71), `OPAL_V1_EMERALDBAY` **231.14** (was 232.25), `ZERO` **208.31** (was 207.73), `MID` **200.14** (was 198.85), `MAX_ABS` **124.40** (was 124.23), `BLISS_EXPR` **101.13** (was 100.96), `ADD` **100.00**.
- Notice `LOEWE_EXPR` (232.98) and `OPAL_V1_EMERALDBAY` (231.14) swapped places 7th/8th under the fixed SHA-256 few-shot draws; all top-6 rankings and all promotion gate outcomes are unchanged.
