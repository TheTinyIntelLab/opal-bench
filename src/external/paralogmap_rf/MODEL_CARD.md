# ParalogMap-RF

A random forest learns standardized MID residuals from single-gene growth and symmetric paralog, STRING, GO and CORUM annotations.

## Licence and provenance

The adapter is an independent MIT implementation. Ensembl, STRING, GO and CORUM assets retain their source terms. The feature design draws on Flister et al. (Cell Reports, 2025) and Daldal, Ajmal, Adams and Ryan (Genome Medicine, 2026). This is a separate adapter from DeKegel-RF. The hyperparameters come from the Opal Cycle 5–8 benchmark. [Flister et al.](https://doi.org/10.1016/j.celrep.2025.116512) · [Daldal et al.](https://doi.org/10.1186/s13073-026-01759-y) · [De Kegel et al.](https://doi.org/10.1016/j.cels.2021.08.006)

## Scoring

`opal_bench.external.paralogmap_rf:make_method` defaults to the middle of the three configurations. The scorer runs this adapter on the development split only, and `--split test` and `--split fresh` reject it. Opal-Bench scored it on the locked test and SHEN26 in a post-hoc round after the locked round. That round is not preregistered. [Registration and SHA-256](../../../PREREG_EXTERNAL.sha256.json) · [Post-hoc frontier round](../../../leaderboard/LEADERBOARD.md#post-hoc-frontier-round)
