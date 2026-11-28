# Geneformer V2-104M ridge

Extract the input word embedding tensor from ctheodoris/Geneformer at revision 1f7fbae4e469a5f4f1af8c111a529cfe1b3829f5 and use the gc104M vocabulary to map Ensembl IDs. The PCA/ridge head fits fitness residuals on the permitted training labs. The checkpoint's contextual encoder is unused.

## Licence and provenance

Geneformer checkpoint Apache-2.0. Adapter MIT. The report describes a transfer from token embeddings. The original cellular pretraining item-level overlap is unverified. [Pinned checkpoint](https://huggingface.co/ctheodoris/Geneformer/tree/1f7fbae4e469a5f4f1af8c111a529cfe1b3829f5/Geneformer-V2-104M)

## Scoring

`opal_bench.external.geneformer:make_method` implements the benchmark interface. The adapter declares its candidate configurations in `CONFIGS`. The scoring runner freezes the development choice in the method's selection receipt before locked evaluation. The function's default is the middle grid point for standalone use. See the [registration](../../../PREREG_EXTERNAL.md) for the k-shot rule and resource budget.

The shipped development pilot selected grid entry 1, `(16, 10.0)`. The locked comparison requires selection on the clean development cohort.
