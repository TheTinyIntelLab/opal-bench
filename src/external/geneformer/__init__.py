from ..common import linear_embedding

CONFIGS = ((16, 10.0), (32, 100.0), (64, 1000.0))
ASSETS = ("geneformer-104m.npz",)


def make_method(train, config=CONFIGS[1]):
    return linear_embedding(train, "geneformer-104m", config)
