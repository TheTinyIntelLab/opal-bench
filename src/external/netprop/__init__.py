"""Random walk on both endpoints, with restart at measured target pairs."""

import numpy as np

from ..common import GrowthPredictor, graph, row_normalize

CONFIGS = (0.25, 0.5, 0.75)
ASSETS = ("string.tsv.gz",)


def make_method(train, config=CONFIGS[1]):
    genes, edges = graph("string")
    transition = row_normalize(edges)

    def adapt(cal, ev, residual):
        a, b = genes.get_indexer(cal.a), genes.get_indexer(cal.b)
        valid = (a >= 0) & (b >= 0)
        seed_ids = np.r_[a[valid], b[valid]]
        seeds = np.zeros((len(genes) + 1, len(seed_ids)), dtype=np.float32)
        seeds[seed_ids, np.arange(len(seed_ids))] = 1
        diffusion = seeds[:-1].copy()
        for _ in range(12):
            diffusion = config * seeds[:-1] + (1 - config) * (transition @ diffusion)
        a_weights, b_weights = np.split(np.vstack((diffusion, seeds[-1:])), 2, axis=1)
        i, j = genes.get_indexer(ev.a), genes.get_indexer(ev.b)
        correction = np.empty(len(ev))
        for start in range(0, len(ev), 4096):
            sl = slice(start, start + 4096)
            weight = a_weights[i[sl]] * b_weights[j[sl]] + a_weights[j[sl]] * b_weights[i[sl]]
            correction[sl] = (weight @ residual[valid]) / (weight.sum(axis=1) + 0.1)
        return correction

    predictor = GrowthPredictor(lambda rows: rows.MID.to_numpy(), adaptation=adapt)
    predictor.calibration_params = 0
    return predictor
