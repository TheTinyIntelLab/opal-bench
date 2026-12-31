# emeraldbay-chem

`CPA_STYLE` leads the sealed holdout at **361.88**, first of 12, alongside **208.31** for `ZERO` and **231.14** for `OPAL_V1_EMERALDBAY`. ADD is a weak anchor because summing single-drug effects also adds vehicle noise. [Leaderboard](leaderboard.md) · [Sealed receipt](receipts/CPA_STYLE__sealed.json)

Every entrant is scored on the 12 unseen cell lines at k = 0, 2, 5 and 10, with separate unseen combination, drug and dose evaluations and a secondary 2,048-gene panel. The per-entrant ratios and intervals are on the [leaderboard](leaderboard.md) and in the [benchmark report](../BENCHMARK_REPORT.md). [Track specification](TRACK_SPEC.md) · [Research record](records/RESEARCH_RECORD.md)

The frozen v2.0.0 resource columns on the [leaderboard](leaderboard.md) cover the Track A fit, Track A zero-shot inference and the first fitted model before adaptation, measured on one thread. The [v2.1 errata](../V2_1_ERRATA.md#emeraldbay-resource-measurements) records the full-scope replay measurements.

## Reproducibility and Opal v1 audit

The handoff replaced Python's process-dependent context hash with SHA-256 seeding and moved the single-thread BLAS settings before NumPy import in the confirmation script. The authors rescored the 12 baselines and verified matching results across `PYTHONHASHSEED=1` and `42`. [Reproducibility record](records/RESEARCH_RECORD.md#post-confirmation-reproducibility-fix-2026-12-31-ist) · [Holdout ledger](records/SPENT_HOLDOUT_LEDGER.json)

The shipped Opal v1 checkpoint was never honestly scored on held-out pairs. It was fitted on 54 pairs from 6 of 116 shards and shipped with `combination_outcomes_included: false`, `formal_guarantee: false`, and `diagnostic_only_no_coverage_guarantee`. The `OPAL_V1_EMERALDBAY` row is the v1 configuration refitted for this benchmark. [V1 audit](TRACK_SPEC.md#audit-of-opal-v1-opal-emeraldbay)

## Local verification

Check the receipt-backed leaderboard from the repository root without installing scoring dependencies or loading data:

```sh
python tracks/emeraldbay-chem/build_leaderboard.py --check
```

Local scoring additionally needs NumPy, SciPy, pandas, RDKit, and a parquet reader such as PyArrow. On Windows, install psutil for peak process memory measurement. Set `OPAL_EMERALDBAY_DATA` to the directory containing `emeraldbay_full_2048.npz` and `group_counts.parquet`, and `OPAL_EMERALDBAY_RAW` to the directory with the upstream `metadata/` files. With Opal-Bench installed, run `python tracks/emeraldbay-chem/run_worker.py SINGLES_RIDGE dev --output-dir /path/to/replays` to replay a development baseline. The worker writes a new receipt and refuses to overwrite an existing file.

The track's scoring harness is GPL-3.0-only. Tahoe Therapeutics / Tahoe Bio's pinned EmeraldBay revision contains conflicting licence statements, and the track follows CC BY 4.0 attribution terms. [Data licences](DATA_LICENSES.md) · [Preregistration](PREREGISTRATION_BENCH.json) · [Handoff provenance](PROVENANCE.json)

## Review notes, harness amendment, and scope

- **Holdout retirement:** Counting the 12 pre-seeding-fix baseline evaluations documented in `records/RESEARCH_RECORD.md` and the 12 rescored baselines, this cohort recorded 24 sealed evaluations and crossed the 20-evaluation retirement threshold (`retired-threshold-reached`). v2.1 adds 12 sealed monitoring replays.
- **Harness amendment:** The v2.0.0 protocol records three harness SHA-256 digests (preregistered `fb227f768482...`, handoff SHA-256 seeding fix `fb18cf69f9a1...`, and hardened checkout in `PROVENANCE.json`); historical receipts were produced by the handoff harness and are preserved unchanged.
- **Track C sample count:** Track C reports 402 directional unseen-drug evaluations across **201 unique drug-pair conditions** (each pair evaluated once with drug A held out and once with drug B held out).
- **v2.0.0 resource measurement scope.** `infer_ms_per_pair` measures Track A zero-shot inference, the cap uses wall-clock time, and footprint is measured on the first fitted fold before few-shot adaptation.
- **v2.1 measurement and qualification.** The worker records four CPU stages across A–D and the peak serialized inference footprint including adaptation. The leaderboard adds the strict ZERO and positive-correlation qualification floor to the frozen score table. See the [errata](../V2_1_ERRATA.md) for replay scope and before/after values.
- **Reproduction scope:** Leaderboard and checksum verification are self-contained here; raw aggregation and external winner checkpoints live outside this repository.
