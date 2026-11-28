from ..common import linear_embedding

CONFIGS = ((16, 10.0), (32, 100.0), (64, 1000.0))
ASSETS = ("genept.npz",)


def make_method(train, config=CONFIGS[1]):
    return linear_embedding(train, "genept", config, additive=True)
