"""Outcome-free paralog and network features with a growth random forest."""

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

from ..common import GrowthPredictor, assets, graph, row_weights

CONFIGS = ((32, 8, 8), (48, 12, 5), (64, 16, 3))
ASSETS = ("string.tsv.gz", "paralogs.tsv.gz", "go-terms.tsv.gz", "corum.tsv.gz")


def make_method(train, config=CONFIGS[1]):
    genes, network = graph("string")
    paralogs = pd.read_csv(assets() / "paralogs.tsv.gz", sep="\t")
    identity = {(min(a, b), max(a, b)): value for a, b, value in paralogs.itertuples(index=False, name=None)}
    family_size = pd.concat([paralogs.a, paralogs.b]).value_counts().add(1).to_dict()
    go = pd.read_csv(assets() / "go-terms.tsv.gz", sep="\t").groupby("gene").term.agg(frozenset).to_dict()
    corum = pd.read_csv(assets() / "corum.tsv.gz", sep="\t").groupby("gene").complex.agg(frozenset).to_dict()
    neighbours = [frozenset(network.indices[network.indptr[i]:network.indptr[i + 1]])
                  for i in range(len(genes))] + [frozenset()]
    empty = frozenset()

    def features(rows):
        a, b = rows.a.to_numpy(), rows.b.to_numpy()
        i, j = genes.get_indexer(a), genes.get_indexer(b)
        string = np.zeros(len(rows))
        matched = (i >= 0) & (j >= 0)
        string[matched] = np.asarray(network[i[matched], j[matched]]).ravel()
        x = np.empty((len(rows), 7), dtype=np.float32)
        for index, (first, second) in enumerate(zip(a, b)):
            pa, pb = go.get(first, empty), go.get(second, empty)
            families = sorted((family_size.get(first, 1), family_size.get(second, 1)))
            x[index] = (identity.get(tuple(sorted((first, second))), 0), *families, string[index],
                        len(neighbours[i[index]] & neighbours[j[index]]),
                        len(pa & pb) / max(1, len(pa | pb)),
                        len(corum.get(first, empty) & corum.get(second, empty)))
        return x

    trees, depth, leaf = config
    model = RandomForestRegressor(n_estimators=trees, max_depth=depth, min_samples_leaf=leaf,
                                  max_features=1.0, random_state=371, n_jobs=1)
    model.fit(features(train), (train.y - train.ADD).to_numpy(), sample_weight=row_weights(train))
    params = sum(int(tree.tree_.n_leaves + 2 * (tree.tree_.node_count - tree.tree_.n_leaves))
                 for tree in model.estimators_)
    return GrowthPredictor(lambda rows: rows.ADD.to_numpy() + model.predict(features(rows)), params)
