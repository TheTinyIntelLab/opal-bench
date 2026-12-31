# Data licenses — growth-blind track

All 16 screens used in `tracks/growth-blind` come directly from `data/redistributable/bench_pairs.csv.gz`, which contains only open-licence screens audited in the repository root `DATA_LICENSES.md`. No restricted, non-commercial, or no-derivatives datasets (`ABBVIE25`, `KLINGBEIL24`, `SCHEMATIC25`, `DU17`, `HAN17`, `PARPI25`, `RAS+`, `ChemoGenix`) are used, trained on, or redistributed. Previously spent holdouts (`BURGOLD25`, `SHEN26`) are also excluded from both training and holdout.

| Screen | Role in `growth-blind` | Modality | Primary record | Licence |
| --- | --- | --- | --- | --- |
| `SPIDR25` | **Sealed holdout** | CRISPRi | Fielden 2025, Nature (PMC12018271, Suppl. Table 8) | CC BY 4.0 |
| `CHYMERA20` | **Sealed holdout** | Cas9 + Cas12a hybrid | Gonatopoulos-Pournatzis 2020, Nat Biotechnol (GEO GSE144281) | GEO public data (no restrictions) |
| `SLC25` | **Sealed holdout** | Cas9 | Wolf 2025, Mol Syst Biol (PMC12130552, Dataset EV3) | CC BY 4.0 |
| `TANG22` | **Sealed holdout** | Cas9 | SLKB (Gökbağ et al., NAR 2024; figshare 22902839) | GPL-3.0+ |
| `HORLBECK18`, `DIEHL21`, `ITO21`, `NAJM18`, `PARRISH21`, `SHEN17`, `THOMPSON21`, `WONG16`, `ZHAO18` | Training (gene-purged) | CRISPRi / Cas9 | SLKB (figshare 22902839) | GPL-3.0+ |
| `DEDE20` | Training (gene-purged) | enCas12a | Dede 2020, Genome Biol (figshare 13101142; PMC7558751) | CC BY 4.0 / CC0 |
| `HARLE25` | Training (gene-purged) | Cas9 | Harle 2025, Genome Biol (PMC12445041) | CC BY 4.0 |
| `IN4MER24` | Training (gene-purged) | enAsCas12a | Esmaeili Anvar 2024, Nat Commun (PMC11055879) | CC BY 4.0 |

## Bundled open-licence priors used by Opal v2 (17 built-in features)

- **DepMap 24Q4 Public** (`depmap_24q4_features.npz`, figshare+ 27993248): **CC BY 4.0**.
- **STRING v12.0** (`gene_pair_priors.csv.gz`, combined score): **CC BY 4.0** with attribution.
- **Ensembl Compara** (`gene_pair_priors.csv.gz`, human paralog identity): open / no restrictions.

Track code and exported artifacts are licensed under **GPL-3.0-only**.
