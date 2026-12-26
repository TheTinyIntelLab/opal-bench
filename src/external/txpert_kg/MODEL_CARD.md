# TxPert-KG

This CPU adaptation to scalar growth residuals uses spectral diffusion over STRING, GO similarity and CORUM co-complex graphs. A ridge head learns from symmetric graph features and measured single-gene growth. It implements a distinct scalar architecture from the upstream transcriptomic model.

## Licence and provenance

Independent MIT implementation based on ideas from Wenkel et al. (Nature Biotechnology, 2026). The upstream TxPert repository has no standard licence. The adapter uses original code and learns its own weights. [Paper](https://doi.org/10.1038/s41587-026-03113-4) · [Upstream repository](https://github.com/valence-labs/TxPert)

## Scoring

`opal_bench.external.txpert_kg:make_method` defaults to the middle of the three configurations. The scorer runs this adapter on the development split only, and `--split test` and `--split fresh` reject it. Opal-Bench scored it on the locked test and SHEN26 in a post-hoc round after the locked round. That round is not preregistered. [Registration and SHA-256](../../../PREREG_EXTERNAL.sha256.json) · [Post-hoc frontier round](../../../leaderboard/LEADERBOARD.md#post-hoc-frontier-round)
