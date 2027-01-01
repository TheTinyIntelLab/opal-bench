<!-- SPDX-License-Identifier: GPL-3.0-only -->
# External adapter model cards

One card per external adapter in `src/external/`: what it computes, the licence and
provenance of its code and assets, and the dependencies it declares beyond the base
install.

The `external` extra in [`pyproject.toml`](../../pyproject.toml) covers the shared
dependencies — `scipy`, `scikit-learn`, `psutil`, `safetensors` and `threadpoolctl` —
pinned for scoring by [`requirements.lock`](../../requirements.lock) and
[`requirements-scoring.lock`](../../requirements-scoring.lock), which also pins `torch`
for GEARS-fitness and scLAMBDA-fitness. Three dependencies are outside both and need a
separate step:

| Dependency | Needed by | How to install |
| --- | --- | --- |
| `lightgbm` | TL-iGeneCombo | `pip install lightgbm`; no version is pinned, so record the installed version with any result |
| `opal-research==1.0.0` | Opal-v1-API-K562 | the [v1.0.0 wheel](https://github.com/TheTinyIntelLab/opal/releases/tag/v1.0.0), with the pinned growth bundle passed as `--opal-v1 DIR` |
| `torch` | GEARS-fitness, scLAMBDA-fitness | in `requirements-scoring.lock`, not in the `external` extra |

## How these adapters are scored

Every adapter exposes `make_method` and declares its candidate configurations in
`CONFIGS`. The scoring runner freezes the development choice in the method's selection
receipt before locked evaluation; `make_method`'s own default is the middle grid point,
for standalone use. See the [registration](../../PREREG_EXTERNAL.md) for the k-shot rule
and the resource budget.

The **registered** adapters were scored under that preregistration. The **post-hoc** adapters
run on the development split only — `--split test` and `--split fresh` reject them — and
Opal-Bench scored them on the locked test and SHEN26 in a round held after the locked
round. That round is **not** preregistered.
[Registration and SHA-256](../../PREREG_EXTERNAL.sha256.json) ·
[Post-hoc frontier round](../../leaderboard/LEADERBOARD.md#post-hoc-frontier-round)

Where a card names a shipped development pilot, that pilot selected the stated grid entry;
the locked comparison still requires selection on the clean development cohort.

| Adapter | Module | Round | Declared dependencies |
| --- | --- | --- | --- |
| [AE-Linear](#ae-linear) | `opal_bench.external.ae_linear` | registered | `numpy`, `pandas`, `scipy`, `scikit-learn` |
| [AE-MultiFM-Ridge](#ae-multifm-ridge) | `opal_bench.external.ae_multifm_ridge` | post-hoc | `numpy`, `pandas`, `scipy`, `scikit-learn` |
| [DeKegel-RF](#dekegel-rf) | `opal_bench.external.dekegel_rf` | registered | `numpy`, `pandas`, `scipy`, `scikit-learn` |
| [GAIN-MLP](#gain-mlp) | `opal_bench.external.gain_mlp` | post-hoc | `numpy`, `pandas`, `scipy`, `scikit-learn` |
| [GEARS-fitness](#gears-fitness) | `opal_bench.external.gears` | registered | `numpy`, `pandas`, `scipy`, `torch` |
| [Geneformer V2-104M ridge](#geneformer-v2-104m-ridge) | `opal_bench.external.geneformer` | registered | `numpy`, `pandas`, `scipy`, `scikit-learn`, `safetensors` |
| [GenePert](#genepert) | `opal_bench.external.genepert` | registered | `numpy`, `pandas`, `scipy` |
| [NetProp](#netprop) | `opal_bench.external.netprop` | registered | `numpy`, `pandas`, `scipy` |
| [NG-MC](#ng-mc) | `opal_bench.external.ng_mc` | registered | `numpy`, `pandas`, `scipy`, `scikit-learn` |
| [Opal-v1-API-K562](#opal-v1-api-k562) | `opal_bench.external.opal_v1` | registered | `opal-research==1.0.0`, `numpy>=2.1,<3` |
| [ParalogMap-RF](#paralogmap-rf) | `opal_bench.external.paralogmap_rf` | post-hoc | `numpy`, `pandas`, `scipy`, `scikit-learn` |
| [PiLSL-GNN](#pilsl-gnn) | `opal_bench.external.pilsl` | post-hoc | `numpy`, `pandas`, `scipy`, `scikit-learn` |
| [scBIG module ridge](#scbig-module-ridge) | `opal_bench.external.scbig` | registered | `numpy`, `pandas`, `scipy`, `scikit-learn` |
| [scGPT whole-human PCA ridge](#scgpt-whole-human-pca-ridge) | `opal_bench.external.scgpt` | registered | `numpy`, `pandas`, `scipy`, `scikit-learn` |
| [scLAMBDA-fitness](#sclambda-fitness) | `opal_bench.external.sclambda` | post-hoc | `numpy`, `pandas`, `scipy`, `scikit-learn`, `torch` |
| [Singles ridge](#singles-ridge) | `opal_bench.external.singles_ridge` | registered | `numpy`, `pandas`, `scipy` |
| [TL-iGeneCombo](#tl-igenecombo) | `opal_bench.external.tl_igenecombo` | post-hoc | `numpy`, `pandas`, `scipy`, `lightgbm` |
| [TxPert-KG](#txpert-kg) | `opal_bench.external.txpert_kg` | post-hoc | `numpy`, `pandas`, `scipy`, `scikit-learn` |

## Cards

### AE-Linear

PCA of GenePT-ADA vectors learned on unique mapped training genes, followed by a weighted ridge head. The scalar prediction adds the two gene corrections to the measured additive fitness. The experiment follows the paper's linear/additive comparison on the inputs available here.

Ahlmann-Eltze, Huber and Anders, Nature Methods 2025. The upstream code is MIT. This adapter is an independent MIT implementation. The GenePT data are CC BY 4.0. [Paper](https://doi.org/10.1038/s41592-025-02772-6) · [GenePT deposit](https://doi.org/10.5281/zenodo.10833191)

The shipped development pilot selected grid entry 3, `(64, 1000.0)`. The locked comparison requires selection on the clean development cohort.

### AE-MultiFM-Ridge

Extends AE-Linear with GenePT, Geneformer and scGPT embeddings. Each bank is normalized and projected using PCA fitted on mapped training genes. The ridge head learns ADD residuals from symmetric sums, absolute differences and products.

Independent MIT adapter extending Ahlmann-Eltze, Huber and Anders (Nature Methods, 2025). GenePT data are CC BY 4.0, the Geneformer 104M checkpoint is Apache-2.0, and the scGPT source is MIT. The contextual encoders are unused. [AE-Linear paper](https://doi.org/10.1038/s41592-025-02772-6) · [GenePT deposit](https://doi.org/10.5281/zenodo.10833191) · [Pinned Geneformer checkpoint](https://huggingface.co/ctheodoris/Geneformer/tree/1f7fbae4e469a5f4f1af8c111a529cfe1b3829f5/Geneformer-V2-104M) · [Pinned scGPT source bank](https://huggingface.co/datasets/BoevaLab/Gene-Embedding-Hub-dataset/tree/be4ceda18f562560c3f2253f054e2c3e5b97d31f/data/embeddings/scgpt_whole_human)

### DeKegel-RF

Regress residual growth with a random forest, replacing the source binary target with growth residual over ADD. Features use paralog sequence identity, direct paralog counts, physical STRING score and shared neighbours, GO Jaccard and shared CORUM complexes. This runs only with complete independently sourced annotation assets.

Independent MIT implementation. Ensembl, STRING, GO and CORUM materials retain source terms. The required normalized tables are listed in the asset notes. [De Kegel et al. random-forest paper](https://doi.org/10.1016/j.cels.2021.08.006) · [CORUM](https://mips.helmholtz-muenchen.de/corum/)

The shipped development pilot selected grid entry 1, `(32, 8, 8)`. The locked comparison requires selection on the clean development cohort.

### GAIN-MLP

A small MLP learns standardized MID residuals from symmetric pair annotations and single-gene growth. Its inputs are standardized on the sampled training rows and clipped at six standard deviations.

This independent MIT implementation follows an Opal Cycle 5–8 reference baseline. GAIN-MLP has no published upstream method. The annotation assets retain their source terms.

### GEARS-fitness

Learn per-gene factors on allowed fitness labels. Propagate one step on a human GO Jaccard graph and sum the endpoint factors before a small MLP. Genes unobserved in training inherit only from their graph neighbours. The output is residual over ADD.

Independent MIT implementation from Roohani, Huang and Leskovec's GEARS paper. Upstream code MIT. GO annotations CC BY 4.0. Original expression uncertainty and transcriptome outputs are outside this adaptation. [Paper](https://doi.org/10.1038/s41587-023-01905-6) · [GO terms](https://geneontology.org/docs/go-citation-policy/)

The shipped development pilot selected grid entry 1, `(8, 12, 0.02)`. The locked comparison requires selection on the clean development cohort.

### Geneformer V2-104M ridge

Extract the input word embedding tensor from ctheodoris/Geneformer at revision 1f7fbae4e469a5f4f1af8c111a529cfe1b3829f5 and use the gc104M vocabulary to map Ensembl IDs. The PCA/ridge head fits fitness residuals on the permitted training labs. The checkpoint's contextual encoder is unused.

Geneformer checkpoint Apache-2.0. Adapter MIT. The report describes a transfer from token embeddings. The original cellular pretraining item-level overlap is unverified. [Pinned checkpoint](https://huggingface.co/ctheodoris/Geneformer/tree/1f7fbae4e469a5f4f1af8c111a529cfe1b3829f5/Geneformer-V2-104M)

The shipped development pilot selected grid entry 1, `(16, 10.0)`. The locked comparison requires selection on the clean development cohort.

### GenePert

The ridge head predicts residual over ADD from the sum and elementwise product of the two unprojected GenePT-ADA embeddings. Missing genes map to zero. The Ada vectors come from the pinned Hub's symbol-mapped export of the Chen et al. release.

Opal-Bench adapter MIT. GenePT data CC BY 4.0. NCBI textual summaries and language-model pretraining do not support a verifiable assertion of screen non-exposure. [GenePT deposit](https://doi.org/10.5281/zenodo.10833191) · [Pinned source bank](https://huggingface.co/datasets/BoevaLab/Gene-Embedding-Hub-dataset/tree/be4ceda18f562560c3f2253f054e2c3e5b97d31f/data/embeddings/genept_ada)

The shipped development pilot selected grid entry 3, `(0, 100.0)`. The locked comparison requires selection on the clean development cohort.

### NetProp

Walk on the fixed STRING physical network and weight labelled target-pair residuals by the product of diffused endpoint weights, summed over pair orientations. MID is its frozen prediction and its zero-shot result.

MIT implementation. STRING v12.0 physical network retains CC BY 4.0 attribution. No upstream fitted weights. [STRING licence](https://string-db.org/cgi/access?footer_active_subpage=licensing)

The shipped development pilot selected grid entry 2, `0.5`. The locked comparison requires selection on the clean development cohort.

### NG-MC

Fit two factors on observed ADD residuals. The prediction averages the two orientations and uses STRING graph regularization for observed genes, then harmonic extension for unseen genes. All fitted labels are from development labs outside the fold.

Independent MIT implementation motivated by Žitnik and Zupan's network-guided matrix completion and Horlbeck's interaction-map work. STRING data retain attribution under CC BY 4.0. No external interaction fitness matrix or weights are used. [Network-guided matrix completion](https://doi.org/10.1093/bioinformatics/btv263) · [STRING licence](https://string-db.org/cgi/access?footer_active_subpage=licensing)

The shipped development pilot selected grid entry 3, `(32, 1.0)`. The locked comparison requires selection on the clean development cohort.

### Opal-v1-API-K562

This entry uses the official growth API and the exported HORLBECK18 K562 checkpoint. It calls the same adapter as the historical public benchmark. The Opal model predicts where its source checkpoint supports a pair and the benchmark falls back to MID elsewhere. A development fold holding out HORLBECK18 uses MID throughout. The k-shot variant fits the same six-coefficient residual correction as the other external heads on the assigned target pairs.

The source code is MIT. The growth bundle carries separate terms and contains upstream measured reference values. Keep it outside the benchmark repository. The exact wheel, manifest, checkpoint and schema digests are in amendment 01 in the [receipt archive](../../leaderboard/external-receipts.zip). The Tiny Intelligence Lab built both Opal and Opal-Bench and had already seen every public benchmark track.

### ParalogMap-RF

A random forest learns standardized MID residuals from single-gene growth and symmetric paralog, STRING, GO and CORUM annotations.

The adapter is an independent MIT implementation. Ensembl, STRING, GO and CORUM assets retain their source terms. The feature design draws on Flister et al. (Cell Reports, 2025) and Daldal, Ajmal, Adams and Ryan (Genome Medicine, 2026). This is a separate adapter from DeKegel-RF. The hyperparameters come from the Opal Cycle 5–8 benchmark. [Flister et al.](https://doi.org/10.1016/j.celrep.2025.116512) · [Daldal et al.](https://doi.org/10.1186/s13073-026-01759-y) · [De Kegel et al.](https://doi.org/10.1016/j.cels.2021.08.006)

### PiLSL-GNN

This CPU adaptation to scalar growth residuals propagates GO features over STRING and fits an MLP on the resulting pair representation, local network structure and measured single-gene growth. It implements a distinct scalar architecture from the upstream synthetic-lethality classifier.

Independent MIT implementation inspired by Liu et al. (Bioinformatics, 2022). Upstream PiLSL is MIT. The adapter uses original code and learns its own weights. [Paper](https://doi.org/10.1093/bioinformatics/btac476) · [Upstream repository](https://github.com/JieZheng-ShanghaiTech/PiLSL)

### scBIG module ridge

Use an independently implemented analogue of scBIG's gene-relation clustering. Cluster the GO graph into modules, then estimate singles, gene-module and module-pair effects with shrinkage on allowed growth outcomes. This measures the module representation under scalar supervision. The original conditional flow, transcriptome inputs and model weights are outside the available task.

MIT adapter. Official scBIG source MIT. The only external model input is the GO graph under CC BY 4.0. [Ruan et al., ICML 2026](https://arxiv.org/abs/2602.04901) · [Source](https://github.com/ttruan2426-dot/scBIG)

The shipped development pilot selected grid entry 1, `(16, 1.0)`. The locked comparison requires selection on the clean development cohort.

### scGPT whole-human PCA ridge

Use the pinned Gene Embedding Hub export of the official whole-human input gene encoder. Fit PCA only on training genes. Use the same ridge as Geneformer. The checkpoint's contextual encoder is unused.

scGPT source MIT. Adapter MIT. The corpus-level provenance does not establish sample-level independence from the benchmark. [scGPT](https://github.com/bowang-lab/scGPT) · [Pinned source bank](https://huggingface.co/datasets/BoevaLab/Gene-Embedding-Hub-dataset/tree/be4ceda18f562560c3f2253f054e2c3e5b97d31f/data/embeddings/scgpt_whole_human)

The shipped development pilot selected grid entry 1, `(16, 10.0)`. The locked comparison requires selection on the clean development cohort.

### scLAMBDA-fitness

This CPU adaptation to scalar growth residuals uses a GenePT PCA encoder with separate additive, symmetric interaction and single-gene growth branches. It implements a distinct scalar architecture from the upstream single-cell model.

Independent MIT implementation inspired by Wang, Liu, Zhao, Cheng and Zhao (bioRxiv, 2024). The upstream scLAMBDA repository is GPL-3.0. The adapter uses original code and learns its own weights. GenePT data are CC BY 4.0. [Paper](https://doi.org/10.1101/2024.12.04.626878) · [Upstream repository](https://github.com/gefeiwang/scLAMBDA) · [GenePT deposit](https://doi.org/10.5281/zenodo.10833191)

### Singles ridge

Six order-invariant single-gene terms fit a lab-balanced ridge correction to MID. Each k-shot draw adds a ridge correction to the same six features. This is a learned zero-shot control for the contribution of annotations and embeddings.

MIT. No external assets or weights. [Registered method](../../PREREG_EXTERNAL.md)

The shipped development pilot selected grid entry 3, `1000.0`. The locked comparison requires selection on the clean development cohort.

### TL-iGeneCombo

One LightGBM model per training lab learns standardized MID residuals from the ParalogMap-RF features. The frozen prediction averages the source models. Target calibration uses ridge stacking on source predictions and six single-gene growth features.

Independent MIT implementation inspired by Gokbag et al., Bioinformatics 2026. The upstream TL-iGeneCombo repository is GPL-3.0. This adapter uses independently written code and the same annotation assets as ParalogMap-RF. [Paper](https://doi.org/10.1093/bioinformatics/btag760) · [Upstream repository](https://github.com/BirkanGokbag/TL-iGeneCombo)

### TxPert-KG

This CPU adaptation to scalar growth residuals uses spectral diffusion over STRING, GO similarity and CORUM co-complex graphs. A ridge head learns from symmetric graph features and measured single-gene growth. It implements a distinct scalar architecture from the upstream transcriptomic model.

Independent MIT implementation based on ideas from Wenkel et al. (Nature Biotechnology, 2026). The upstream TxPert repository has no standard licence. The adapter uses original code and learns its own weights. [Paper](https://doi.org/10.1038/s41587-026-03113-4) · [Upstream repository](https://github.com/valence-labs/TxPert)
