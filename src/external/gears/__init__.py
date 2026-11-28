"""Scalar growth adaptation of GO-propagated GEARS gene embeddings."""

import numpy as np
import pandas as pd
from scipy import sparse

from ..common import GrowthPredictor, graph, row_normalize, row_weights

CONFIGS = ((8, 12, 0.02), (16, 18, 0.01), (24, 24, 0.01))
ASSETS = ("go.tsv.gz",)


def make_method(train, config=CONFIGS[1]):
    import torch

    torch.set_num_threads(1)
    torch.manual_seed(371)
    width, epochs, rate = config
    go_genes, edges = graph("go")
    measured = pd.Index(pd.unique(pd.concat([train.a, train.b])))
    genes = go_genes.append(measured.difference(go_genes))
    extra = len(genes) - len(go_genes)
    transition = sparse.block_diag((row_normalize(edges), sparse.csr_matrix((extra, extra))), format="coo")
    adjacency = torch.sparse_coo_tensor(np.vstack((transition.row, transition.col)),
                                        transition.data, transition.shape, dtype=torch.float32).coalesce()
    known = torch.tensor(genes.isin(measured), dtype=torch.float32)[:, None]
    latent = torch.nn.Parameter(torch.randn(len(genes), width) * 0.05)
    head = torch.nn.Sequential(torch.nn.Linear(width + 2, 32), torch.nn.GELU(), torch.nn.Linear(32, 1))
    optimizer = torch.optim.AdamW([latent, *head.parameters()], lr=rate)

    def inputs(rows):
        return (
            torch.tensor(genes.get_indexer(rows.a)),
            torch.tensor(genes.get_indexer(rows.b)),
            torch.tensor(rows[["lo", "hi"]].to_numpy(), dtype=torch.float32),
        )

    def forward(bank, a, b, singles):
        return head(torch.cat((bank[a] + bank[b], singles), dim=1)).squeeze(1)

    def propagate():
        seed = latent * known
        return torch.cat((seed + adjacency @ seed, torch.zeros(1, width)))

    a, b, singles = inputs(train)
    target = torch.tensor((train.y - train.ADD).to_numpy(), dtype=torch.float32)
    weights = torch.tensor(row_weights(train), dtype=torch.float32)
    rng = np.random.default_rng(371)
    for _ in range(epochs):
        for batch in np.array_split(rng.permutation(len(train)), max(1, (len(train) + 16383) // 16384)):
            optimizer.zero_grad()
            residual = forward(propagate(), a[batch], b[batch], singles[batch]) - target[batch]
            (weights[batch] * residual.square()).mean().backward()
            optimizer.step()
    frozen = propagate().detach()

    def point(rows):
        a, b, singles = inputs(rows)
        with torch.no_grad():
            return rows.ADD.to_numpy() + forward(frozen, a, b, singles).numpy()

    return GrowthPredictor(point, int(known.sum()) * width + sum(p.numel() for p in head.parameters()))
