# PiLSL-GNN

This CPU adaptation to scalar growth residuals propagates GO features over STRING and fits an MLP on the resulting pair representation, local network structure and measured single-gene growth. It implements a distinct scalar architecture from the upstream synthetic-lethality classifier.

## Licence and provenance

Independent MIT implementation inspired by Liu et al. (Bioinformatics, 2022). Upstream PiLSL is MIT. The adapter uses original code and learns its own weights. [Paper](https://doi.org/10.1093/bioinformatics/btac476) · [Upstream repository](https://github.com/JieZheng-ShanghaiTech/PiLSL)

## Scoring

`opal_bench.external.pilsl:make_method` defaults to the middle of the three configurations. Opal-Bench supports development scoring for this adapter. Locked scoring requires a preregistration amendment. [Benchmark protocol](../../../PREREG_EXTERNAL.md)
