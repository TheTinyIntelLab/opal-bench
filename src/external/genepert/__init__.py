from ..common import linear_embedding

CONFIGS = ((0, 1.0), (0, 10.0), (0, 100.0))
ASSETS = ("genept.npz",)


def make_method(train, config=CONFIGS[1]):
    return linear_embedding(train, "genept", config, project=False)


def make_report_method(train, config):
    return linear_embedding(train, "genept", config, project=False, reuse_points=True)


def make_dev_factory(config, *, reuse_points=False):
    lab_moments = {}
    return lambda train: linear_embedding(train, "genept", config, project=False, lab_moments=lab_moments,
                                        reuse_points=reuse_points)
