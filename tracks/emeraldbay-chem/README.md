# emeraldbay-chem

Opal v2 EmeraldBay scored **458.64** on the sealed holdout, first of 13, alongside **208.31** for `ZERO` and **361.88** for `CPA_STYLE`. ADD is a weak anchor because summing single-drug effects also adds vehicle noise. The handoff records **PROMOTE** with all four gates passed on the one frozen candidate. [Leaderboard](leaderboard.md) · [Sealed receipt](receipts/OPAL_V2_EMERALDBAY__sealed.json)

On the 12 unseen cell lines, zero-shot MSE was 0.2278 of ADD (95% CI 0.1811–0.2728), with wins in all 12 lines, top-50 differential-expression MSE of 0.0807, and Pearson delta r of 0.7267. The ratios at k = 2, 5, and 10 were 0.2242, 0.2160, and 0.2049. The unseen combination, drug, and dose evaluations yielded ratios of 0.4202, 0.4300, and 0.4096. The development score was 430.63 and the secondary 2,048-gene panel scored 411.38 on the holdout. [Track specification](TRACK_SPEC.md) · [Research record](records/RESEARCH_RECORD.md)

In the frozen v2.0.0 measurement, the first fitted model has 70,140 parameters and uses 125.2 KB gzipped (140,280 bytes raw FP16, 130,046 bytes in the model archive). Track A fit took 0.27 CPU seconds and Track A zero-shot inference took 0.12 milliseconds per pair on one thread. The maximum pair-order difference was 1.1e-16. [Sealed receipt](receipts/OPAL_V2_EMERALDBAY__sealed.json)

## Reproducibility and Opal v1 audit

The handoff replaced Python's process-dependent context hash with SHA-256 seeding and moved the single-thread BLAS settings before NumPy import in the confirmation script. The authors rescored the 12 baselines and the frozen Opal v2 candidate and verified matching results across `PYTHONHASHSEED=1` and `42`. The ledger retains the original confirmation and the deterministic replays of the same candidate. [Reproducibility record](records/RESEARCH_RECORD.md#post-confirmation-reproducibility-fix-2026-12-31-ist) · [Holdout ledger](records/SPENT_HOLDOUT_LEDGER.json)

The shipped Opal v1 checkpoint was never honestly scored on held-out pairs. It was fitted on 54 pairs from 6 of 116 shards and shipped with `combination_outcomes_included: false`, `formal_guarantee: false`, and `diagnostic_only_no_coverage_guarantee`. The `OPAL_V1_EMERALDBAY` row is the v1 configuration refitted for this benchmark. [V1 audit](TRACK_SPEC.md#audit-of-opal-v1-opal-emeraldbay)

## Local verification

Check the receipt-backed leaderboard from the repository root without installing scoring dependencies or loading data:

```sh
python tracks/emeraldbay-chem/build_leaderboard.py --check
```

Local scoring additionally needs NumPy, SciPy, pandas, RDKit, and a parquet reader such as PyArrow. On Windows, install psutil for peak process memory measurement. Set `OPAL_EMERALDBAY_DATA` to the directory containing `emeraldbay_full_2048.npz` and `group_counts.parquet`, and `OPAL_EMERALDBAY_RAW` to the directory with the upstream `metadata/` files. With Opal-Bench installed, run `python tracks/emeraldbay-chem/run_worker.py SINGLES_RIDGE dev --output-dir /path/to/replays` to replay a development baseline. The worker writes a new receipt and refuses to overwrite an existing file.

Opal v2 model code and weights are GPL-3.0-only. Tahoe Therapeutics / Tahoe Bio's pinned EmeraldBay revision contains conflicting licence statements, and the track follows CC BY 4.0 attribution terms. [Data licences](DATA_LICENSES.md) · [Preregistration](PREREGISTRATION_BENCH.json) · [Handoff provenance](PROVENANCE.json)

## Review notes, harness amendment, and scope

- **Holdout retirement:** Counting the 12 pre-seeding-fix baseline evaluations documented in `records/RESEARCH_RECORD.md`, the 12 rescored baselines, and 3 winner evaluations, this cohort had 27 sealed evaluations by v2.0.0 and crossed the 20-evaluation retirement threshold (`retired-threshold-reached`). v2.1 adds 13 sealed monitoring replays.
- **Harness amendment:** The v2.0.0 protocol records three harness SHA-256 digests (preregistered `fb227f768482...`, handoff SHA-256 seeding fix `fb18cf69f9a1...`, and hardened checkout in `PROVENANCE.json`); historical receipts were produced by the handoff harness and are preserved unchanged.
- **Track C sample count:** Track C reports 402 directional unseen-drug evaluations across **201 unique drug-pair conditions** (each pair evaluated once with drug A held out and once with drug B held out).
- **v2.0.0 resource measurement scope.** `infer_ms_per_pair` measures Track A zero-shot inference, the cap uses wall-clock time, and footprint is measured on the first fitted fold before few-shot adaptation.
- **v2.1 measurement and qualification.** The worker records four CPU stages across A–D and the peak serialized inference footprint including adaptation. The leaderboard adds the strict ZERO and positive-correlation qualification floor to the frozen score table. See the [errata](../V2_1_ERRATA.md) for replay scope and before/after values.
- **Reproduction scope:** Leaderboard and checksum verification are self-contained here; raw aggregation and external winner checkpoints live outside this repository.
