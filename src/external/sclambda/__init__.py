"""CPU latent additive and interaction branches for scalar growth."""

import numpy as np
import pandas as pd

from ..ae_multifm_ridge import project_bank
from ..common import GrowthPredictor, balanced_sample, bank, memoise

CONFIGS = ((8, 10, 0.01), (16, 15, 0.01), (32, 20, 0.005))
ASSETS = ("genept.npz",)


def make_method(train, config=CONFIGS[1]):
    import torch

    torch.set_num_threads(1)
    torch.manual_seed(371)
    width, epochs, rate = config
    genes, matrix = bank("genept")
    training_genes = pd.Index(pd.unique(pd.concat([train.a, train.b])))
    projected, pca_params = project_bank(genes, matrix, training_genes, 32)
    vectors = torch.as_tensor(projected, dtype=torch.float32)
    nn = torch.nn
    encoder = nn.Sequential(nn.Linear(vectors.shape[1], width), nn.ReLU(), nn.Linear(width, width))
    additive = nn.Linear(width, 1, bias=False)
    interaction = nn.Sequential(nn.Linear(2 * width, width), nn.ReLU(), nn.Linear(width, 1))
    basal = nn.Linear(4, 1, bias=False)
    parameters = [p for module in (encoder, additive, interaction, basal) for p in module.parameters()]
    optimizer = torch.optim.AdamW(parameters, lr=rate)

    def inputs(rows):
        lo, hi = rows.lo.to_numpy(), rows.hi.to_numpy()
        return (torch.as_tensor(genes.get_indexer(rows.a)), torch.as_tensor(genes.get_indexer(rows.b)),
                torch.as_tensor(np.column_stack((np.ones(len(rows)), lo, hi, lo * hi)), dtype=torch.float32))

    def forward(za, zb, singles):
        pair = torch.cat((za * zb, torch.abs(za - zb)), dim=1)
        return (additive(za + zb) + interaction(pair) + basal(singles)).squeeze(1)

    rows = train.iloc[balanced_sample(train, per_lab=2000)]
    a, b, singles = inputs(rows)
    target = torch.as_tensor((rows.y - rows.MID).to_numpy(), dtype=torch.float32)
    rng = np.random.default_rng(371)
    for _ in range(epochs):
        order = rng.permutation(len(rows))
        for start in range(0, len(rows), 512):
            batch = order[start:start + 512]
            ai, bi = a[batch], b[batch]
            za = encoder(vectors[ai]) * (ai >= 0)[:, None]
            zb = encoder(vectors[bi]) * (bi >= 0)[:, None]
            optimizer.zero_grad()
            loss = (forward(za, zb, singles[batch]) - target[batch]).square().mean()
            loss.backward()
            optimizer.step()

    with torch.no_grad():
        encoded = encoder(vectors)
        encoded[-1].zero_()

    def compute(rows):
        a, b, singles = inputs(rows)
        with torch.no_grad():
            return forward(encoded[a], encoded[b], singles).numpy()

    residual = memoise(compute)
    return GrowthPredictor(lambda rows: rows.MID.to_numpy() + residual(rows),
                           pca_params + sum(p.numel() for p in parameters))
