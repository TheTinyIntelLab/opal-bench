# norman-expression

Opal v2 Norman scored **138.564** on the sealed holdout, first of 12, with **123.885** across all genes and **154.983** on the top 20 differentially expressed genes. The score rises from **117.99** at k = 0 to **165.65** at k = 50, and the full-development fit beats ADD in all three seen-gene regimes, including 0-seen. ADD anchors this standalone leaderboard at 100.000. [Leaderboard](leaderboard.md) · [Sealed receipt](receipts/OPAL_V2_NORMAN_holdout.json)

The handoff recorded **PROMOTE** after one sealed evaluation, but Gate 6 (speed versus Opal v1: 20.79 CPU s vs 14.50 CPU s in the sealed sweep) is **unverified / not established** by the timing records in this repository; the unconditional all-gates-passed promotion verdict is withdrawn pending controlled timing verification while the 138.564 score is preserved. The sealed receipt records 23,560 parameters, 44.0 KB gzipped, and a maximum pair-order difference of 4.44e-16. The handoff reports no FP16 loss in development (127.468 versus 127.467 in its storage comparison). The footprint is about 39× fewer parameters and 157× smaller gzipped than the blind v1 refit. The sealed sweep used 20.79 CPU seconds versus 14.50 for that refit, so the published sweep timings don't establish the speed comparison in the footprint gate. [Preregistration](PREREGISTRATION.md) · [Holdout ledger](SPENT_HOLDOUT_LEDGER.json)

## Opal v1 audit

The original Opal v1 checkpoint was never honestly scored on held-out pairs. It trained on 27 of the 40 now-sealed pairs and logged the expression hypothesis as failed. The **116.434** leaderboard score belongs to `OPAL_V1_KERNEL`, refitted blind to the sealed pairs. [Audit script](audit_v1_frozen.py) · [Refit receipt](receipts/OPAL_V1_KERNEL_holdout.json)

## Local verification

The frozen results, splits and hashes can be inspected directly. Local scoring requires the derived `norman_log2.npz` from GEO `GSE133344`, cross-checked against the CC BY 4.0 scPerturb v1.1 source at Zenodo `7278143`. Set `OPAL_NORMAN_DATA` to its absolute path and use the repository's locked Python environment. For a development-only check from the repository root, run:

```sh
python tracks/norman-expression/scorer.py --spec baselines:make_singles_ridge --mode dev --name SINGLES_RIDGE --no-receipt
```

`build_splits.py` writes its rebuild under `build/norman-expression/` for comparison with the sealed split. `run_baselines.py` writes receipts and touches the holdout ledger, so use an isolated copy for historical replay. The Opal v2 model code and weights are GPL-3.0-only. This checkout contains the scoring harness and receipts, with model weights and derived data supplied separately. [Data licences](DATA_LICENSES.md) · [Registered hashes](PREREGISTRATION.sha256.json) · [Handoff provenance](PROVENANCE.json)

## Review notes and errata

- **Gate 6 speed status:** Sealed sweep timing was 20.79 CPU s for Opal v2 versus 14.50 CPU s for the blind v1 refit; Gate 6 speed superiority is marked **unverified** in this checkout.
- **Preregistration erratum (score 103):** The frozen `PREREGISTRATION.md` (preserved byte-identical) describes a score of 103 as ">3% MSE reduction"; mathematically `1 - 100/103 = 2.9126%`.
- **Development folds:** Development pair/gene CV folds are diagnostic only; only the sealed 40-pair holdout enforces hard seen-gene regime assertions. Recomputed from the registered `norman_log2.npz` (SHA-256 `f67eee81...4c61`) against each fold's actual training genes: in the gene-holdout folds, 17 of the 142 pairs labeled 1-seen are realized 0-seen (fold 0: 4, fold 1: 7, fold 2: 1, fold 3: 2, fold 4: 3), and all pairs labeled 0-seen are realized 0-seen. In the pair folds, which are described as all 2-seen, 19 of 86 evaluation pairs are realized 1-seen and 2 are realized 0-seen (fold 4). Development diagnostics that rely on these labels should be read with that mismatch; the frozen `splits.json` is unchanged.
- **Reproduction scope:** Leaderboard verification and audit checks are self-contained here; raw GSE133344 preprocessing and external winner code live outside this repository.
