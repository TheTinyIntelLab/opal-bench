# TxPert-KG

This CPU adaptation to scalar growth residuals uses spectral diffusion over STRING, GO similarity and CORUM co-complex graphs. A ridge head learns from symmetric graph features and measured single-gene growth. It implements a distinct scalar architecture from the upstream transcriptomic model.

## Licence and provenance

Independent MIT implementation based on ideas from Wenkel et al. (Nature Biotechnology, 2026). The upstream TxPert repository has no standard licence. The adapter uses original code and learns its own weights. [Paper](https://doi.org/10.1038/s41587-026-03113-4) · [Upstream repository](https://github.com/valence-labs/TxPert)

## Scoring

`opal_bench.external.txpert_kg:make_method` defaults to the middle of the three configurations. Opal-Bench supports development scoring for this adapter. Locked scoring requires a preregistration amendment. [Benchmark protocol](../../../PREREG_EXTERNAL.md)
