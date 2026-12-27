# AE-MultiFM-Ridge

Extends AE-Linear with GenePT, Geneformer and scGPT embeddings. Each bank is normalized and projected using PCA fitted on mapped training genes. The ridge head learns ADD residuals from symmetric sums, absolute differences and products.

## Licence and provenance

Independent MIT adapter extending Ahlmann-Eltze, Huber and Anders (Nature Methods, 2025). GenePT data are CC BY 4.0, the Geneformer 104M checkpoint is Apache-2.0, and the scGPT source is MIT. The contextual encoders are unused. [AE-Linear paper](https://doi.org/10.1038/s41592-025-02772-6) · [GenePT deposit](https://doi.org/10.5281/zenodo.10833191) · [Pinned Geneformer checkpoint](https://huggingface.co/ctheodoris/Geneformer/tree/1f7fbae4e469a5f4f1af8c111a529cfe1b3829f5/Geneformer-V2-104M) · [Pinned scGPT source bank](https://huggingface.co/datasets/BoevaLab/Gene-Embedding-Hub-dataset/tree/be4ceda18f562560c3f2253f054e2c3e5b97d31f/data/embeddings/scgpt_whole_human)

## Scoring

`opal_bench.external.ae_multifm_ridge:make_method` defaults to the middle of the three configurations. The scorer runs this adapter on the development split only, and `--split test` and `--split fresh` reject it. Opal-Bench scored it on the locked test and SHEN26 in a post-hoc round after the locked round. That round is not preregistered. [Registration and SHA-256](../../../PREREG_EXTERNAL.sha256.json) · [Post-hoc frontier round](../../../leaderboard/LEADERBOARD.md#post-hoc-frontier-round)
