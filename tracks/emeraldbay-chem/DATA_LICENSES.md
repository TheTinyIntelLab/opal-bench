# Data provenance and licences: `emeraldbay-chem`

This track redistributes no upstream data. The repository holds benchmark code, the locked splits, shard provenance, receipts and ledgers. The raw single-cell matrices, the upstream metadata parquet files, and the derived files built from them (`emeraldbay_full_2048.npz`, `group_counts.parquet`) stay on the scorer's machine.

## EmeraldBay (Tahoe Therapeutics / Tahoe Bio)

| Field | Value |
| --- | --- |
| Dataset | `tahoebio/EmeraldBay` on Hugging Face |
| Producer | Tahoe Therapeutics (Tahoe Bio), MOSAIC platform |
| Pinned revision | `f2a0be6b02f731553657f0115c345b20bb020ede` |
| Scope used | All 116 expression shards (`train-00000` to `train-00115`), 1,831,648 cells; shard hashes in [`data/provenance_shards.json`](data/provenance_shards.json) |

### The two licence statements disagree

The same pinned commit carries two licence statements. Both are quoted verbatim:

- Dataset card `README.md`, YAML front matter:

  ```yaml
  license: cc-by-4.0
  ```

- `LICENSE.md`, first lines:

  ```text
  Creative Commons Legal Code

  CC0 1.0 Universal
  ```

Opal-Bench follows the stricter of the two. Whichever statement governs, this track attributes the dataset to Tahoe Therapeutics / Tahoe Bio under CC BY 4.0 terms. Anyone reusing these benchmark results or rebuilding the derived files should do the same.

**Attribution.** EmeraldBay single-cell perturbation dataset, Tahoe Therapeutics (Tahoe Bio), `https://huggingface.co/datasets/tahoebio/EmeraldBay`, revision `f2a0be6b02f731553657f0115c345b20bb020ede`, used under CC BY 4.0 (the dataset card's licence; `LICENSE.md` in the same commit states CC0 1.0 Universal).

## Other inputs

| Asset | Source | Licence | In this repository? |
| --- | --- | --- | --- |
| Cellosaurus cell-line identifiers (for example `CVCL_0320` = HT-29) | SIB Swiss Institute of Bioinformatics | CC BY 4.0 | Identifiers only |
| RDKit (drug fingerprints and descriptors in `eb_data.py`) | PyPI | BSD-3-Clause | No (dependency) |
| Opal v1 `opal-emeraldbay` checkpoint | `TheTinyIntelLab/opal-emeraldbay` v1.0.0 | CC BY 4.0 (data-derived weights); GPL-3.0-only (code) | No. Scored as the `OPAL_V1_EMERALDBAY` baseline |
| Opal v2 EmeraldBay code and weights | The Tiny Intelligence Lab | GPL-3.0-only | No. Only its receipts are here |

This track uses no data from the restricted-licence growth labs.
