# norman-expression

Opal v1 Kernel leads the sealed holdout at **116.434**, first of 11, with **103.501** across all genes and **130.984** on the top 20 differentially expressed genes. ADD anchors this standalone leaderboard at 100.000. [Leaderboard](leaderboard.md) · [Sealed receipt](receipts/OPAL_V1_KERNEL_holdout.json)

Every listed entrant is scored once on the sealed 40-pair holdout. The frozen preregistration and the holdout ledger record the promotion rules and every spent evaluation. [Preregistration](PREREGISTRATION.md) · [Holdout ledger](SPENT_HOLDOUT_LEDGER.json)

## Opal v1 audit

The original Opal v1 checkpoint was never honestly scored on held-out pairs. It trained on 27 of the 40 now-sealed pairs and logged the expression hypothesis as failed. The **116.434** leaderboard score belongs to `OPAL_V1_KERNEL`, refitted blind to the sealed pairs. [Audit script](audit_v1_frozen.py) · [Refit receipt](receipts/OPAL_V1_KERNEL_holdout.json)

## Local verification

The frozen results, splits and hashes can be inspected directly. Local scoring requires the derived `norman_log2.npz` from GEO `GSE133344`, cross-checked against the CC BY 4.0 scPerturb v1.1 source at Zenodo `7278143`. Set `OPAL_NORMAN_DATA` to its absolute path and use the repository's locked Python environment. For a development-only check from the repository root, run:

```sh
python tracks/norman-expression/scorer.py --spec baselines:make_singles_ridge --mode dev --name SINGLES_RIDGE --no-receipt
```

`build_splits.py` writes its rebuild under `build/norman-expression/` for comparison with the sealed split. `run_baselines.py` writes receipts and touches the holdout ledger, so use an isolated copy for historical replay. The scoring harness is GPL-3.0-only. This checkout contains the scoring harness and receipts, with model weights and derived data supplied separately. [Data licences](DATA_LICENSES.md) · [Registered hashes](PREREGISTRATION.sha256.json) · [Handoff provenance](PROVENANCE.json)

## Review notes and errata

- **Preregistration erratum (score 103):** The frozen `PREREGISTRATION.md` (preserved byte-identical) describes a score of 103 as ">3% MSE reduction"; mathematically `1 - 100/103 = 2.9126%`.
- **Development folds:** Development pair/gene CV folds are diagnostic only; only the sealed 40-pair holdout enforces hard seen-gene regime assertions. Recomputed from the registered `norman_log2.npz` (SHA-256 `f67eee81...4c61`) against each fold's actual training genes: in the gene-holdout folds, 17 of the 142 pairs labeled 1-seen are realized 0-seen (fold 0: 4, fold 1: 7, fold 2: 1, fold 3: 2, fold 4: 3), and all pairs labeled 0-seen are realized 0-seen. In the pair folds, which are described as all 2-seen, 19 of 86 evaluation pairs are realized 1-seen and 2 are realized 0-seen (fold 4). Development diagnostics that rely on these labels should be read with that mismatch; the frozen `splits.json` is unchanged.
- **Reproduction scope:** Leaderboard verification and audit checks are self-contained here; raw GSE133344 preprocessing and external winner code live outside this repository.
