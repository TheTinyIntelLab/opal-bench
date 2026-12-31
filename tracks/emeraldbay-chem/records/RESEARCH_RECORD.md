# EmeraldBay baseline research record

## Selected baseline results (DEV 6-fold CV, 1,024 genes)

| Method | Headline Score | A(k=0) | A(k=10) | B (combo) | C (drug) | D (dose) | Top-50 DE MSE | Pearson r | Params | Gzipped | Diagnosis / Decision |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| *Baseline: `ADD`* | 100.00 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.4184 | 0.2552 | 0 | 0.0 KB | Weak anchor: doubles DMSO vehicle variance. |
| *Baseline: `ZERO`* | 221.50 | 0.4519 | 0.4541 | 0.4519 | 0.4519 | 0.4595 | 0.3089 | 0.0000 | 0 | 0.0 KB | Beats raw `ADD` and `MID` on all-gene MSE. |
| *Baseline: `LOEWE_EXPR`* | 241.60 | 0.4131 | 0.4145 | 0.4155 | 0.4167 | 0.4102 | 0.2728 | 0.2522 | 2 | 0.0 KB | Strongest simple baseline on B/C/D. |
| *Baseline: `OPAL_V1_EMERALDBAY`* | 207.23 | 0.4846 | 0.4789 | 0.7351 | 0.7991 | 0.7445 | 0.1277 | 0.4970 | 1,560,576 | 5,653.7 KB | Overfits with `alpha=0.01`; leaks 992 noisy raw `yA+yB` dims. |
| *Frontier: `CPA_STYLE`* | 346.22 | 0.3019 | 0.2792 | 0.5518 | 0.6100 | 0.4700 | 0.1450 | 0.5628 | 51,744 | 188.1 KB | Best frontier overall; fails on B/C and blurs top-50 DE peaks. |
| *Frontier: `DEEPCE_MULTIDCP`* | 221.70 | 0.4725 | 0.4273 | 0.8436 | 0.9185 | 0.7047 | 0.0925 | 0.5547 | 61,528 | 221.8 KB | Best frontier top-50 DE, but leaks raw `yA+yB` noise & blows up on B/C. |

## Post-Confirmation Reproducibility Fix (2026-12-31, IST)

During independent verification via `release/REPRODUCE.py`, we caught a seeding defect in `bench/harness.py`: `_deterministic_fewshot_splits()` originally seeded the few-shot context draws using Python's built-in `hash(context)`, which varies across interpreter processes with `PYTHONHASHSEED`. Zero-shot Track A (`k = 0`) and Tracks B, C, and D were unaffected and already reproduced bit-for-bit, but the few-shot budgets (`k = 2, 5, 10`) — and therefore the headline `emeraldbay_chem_score` — shifted slightly across fresh processes.

**Fix applied (without altering any pre-registered gate, split, model, or weights):**
1. Replaced `abs(hash(ctx_records[0]["context"])) % 100000` in `bench/harness.py` with a deterministic SHA-256 seed: `int.from_bytes(hashlib.sha256(ctx_records[0]["context"].encode("utf-8")).digest()[:8], "big")`.
2. Moved single-thread BLAS environment guards (`OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, `MKL_NUM_THREADS=1`, `NUMEXPR_NUM_THREADS=1`) before `import numpy` in `release/confirm_sealed.py` so direct runs match the isolated worker bit-for-bit.
3. Tightened `release/REPRODUCE.py` to require `abs(repro_score - receipt_score) < 1e-10`.
4. Re-ran all 12 registered baselines (dev + sealed) and verified the results bit-for-bit across `PYTHONHASHSEED=1` and `PYTHONHASHSEED=42`.

**Corrected stable sealed results (SHA-256 seeded, bit-for-bit reproducible):**
- **Best frontier baseline (`CPA_STYLE`):** **361.88** (previously 358.75).
- **Simple baselines:** `SINGLES_RIDGE` **251.04** (was 249.54), `DEEPCE_MULTIDCP_STYLE` **247.08** (was 248.74), `CHEMCPA_STYLE` **244.09** (was 244.92), `COMBOSC_STYLE` **236.58** (was 237.40), `LOEWE_EXPR` **232.98** (was 231.71), `OPAL_V1_EMERALDBAY` **231.14** (was 232.25), `ZERO` **208.31** (was 207.73), `MID` **200.14** (was 198.85), `MAX_ABS` **124.40** (was 124.23), `BLISS_EXPR` **101.13** (was 100.96), `ADD` **100.00**.
- Notice `LOEWE_EXPR` (232.98) and `OPAL_V1_EMERALDBAY` (231.14) swapped places 6th/7th under the fixed SHA-256 few-shot draws.
