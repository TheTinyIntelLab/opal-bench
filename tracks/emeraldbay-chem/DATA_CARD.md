<!-- SPDX-License-Identifier: GPL-3.0-only -->
# Data card for emeraldbay-chem

Tahoe Therapeutics / Tahoe Bio published [EmeraldBay on Hugging Face](https://huggingface.co/datasets/tahoebio/EmeraldBay) as `tahoebio/EmeraldBay`. The benchmark uses revision `f2a0be6b02f731553657f0115c345b20bb020ede`, all 116 expression shards and 1,831,648 cells. [Shard provenance](data/provenance_shards.json) lists each path, byte count and SHA-256.

## Licence statements at that revision

The Tahoe dataset card `README.md` YAML says, verbatim:

```yaml
license: cc-by-4.0
```

Tahoe's `LICENSE.md` begins, verbatim:

```text
Creative Commons Legal Code

CC0 1.0 Universal
```

Opal-Bench follows the stricter CC BY 4.0 (`CC-BY-4.0`) terms with attribution to Tahoe Therapeutics / Tahoe Bio. The alternate text identifies CC0 1.0 Universal (`CC0-1.0`). The [licence inventory](DATA_LICENSES.md) also records CC BY 4.0 for Cellosaurus identifiers and BSD-3-Clause for RDKit. The Opal v1 reference checkpoint is `TheTinyIntelLab/opal-emeraldbay` v1.0.0 with CC BY 4.0 data-derived weights and GPL-3.0-only code.

**Preprocessing.** The [bench preregistration](PREREGISTRATION_BENCH.json) selects gene panels from DMSO_TF vehicle controls across all shards and uses conditions with at least 20 cells. It defines population-mean effects on the `log2(1 + 10000 × x / libsize)` scale relative to matched vehicle controls. The primary panel contains 1,024 genes, with a 2,048-gene sensitivity panel. [Dataset code](eb_data.py) forms exact-matched drug pairs for Tracks A–C, retains unmatched doses for Track D, and computes chemical features from RDKit and upstream metadata. [Locked splits](data/splits_locked.json) separate 36 DEV and 12 sealed cell lines. Their SHA-256 is `2b39ce2d92f04dded7c34d7bb9c21b95769370f504bdaa3994e265a37865e6d5`.

The local derived matrix `emeraldbay_full_2048.npz` has registered SHA-256 `24bece9cf7de2dd70f9743c033f3e1607fbbd03c34531072e5ae5ed3c6191df4`. The upstream expression and metadata files and derived arrays stay local. The [handoff manifest](PROVENANCE.json) identifies the separate frozen files in this checkout.
