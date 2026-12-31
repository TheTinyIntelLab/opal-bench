<!-- SPDX-License-Identifier: GPL-3.0-only -->
# Opal-Bench data cards

| Track | Measurement and sources | What can be audited in this checkout |
| --- | --- | --- |
| [growth-blind](growth-blind/DATA_CARD.md) | CRISPR growth from 16 licensed screens, including four held-out screens. | Shipped input, source tables, split identities, training purge and source attribution. |
| [norman-expression](norman-expression/DATA_CARD.md) | K562 CRISPRa expression, public GEO `GSE133344`. | Frozen split, preregistration and derived-array identity. The array must be supplied locally. |
| [emeraldbay-chem](emeraldbay-chem/DATA_CARD.md) | Tahoe Therapeutics / Tahoe Bio EmeraldBay drug-pair expression, pinned dataset revision. | Shard digests, split, preprocessing description, input identity and licence discrepancy. Raw and derived data stay local. |
| [growth (legacy)](../DATASET_CARD.md) | Historical growth evaluation, including box-only restricted inputs. | Shipped public fixtures and aggregate receipts. See the [root licence audit](../DATA_LICENSES.md) for the registered restricted-lab history. |

Use each card's licences and source identifiers for attribution. The [published checksum inventory](../SHA256SUMS.txt) identifies shipped bytes. The per-track lock records identify the exact benchmark inputs even where data cannot be shipped.
