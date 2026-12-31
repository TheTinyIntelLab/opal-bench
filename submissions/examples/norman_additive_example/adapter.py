# SPDX-License-Identifier: GPL-3.0-only
"""Stateless additive adapter for the synthetic submission example."""


class Additive:
    def __init__(self, singles):
        self.singles = singles

    def fit(self, pairs, y):
        pass

    def predict(self, pairs):
        return self.singles[pairs].sum(axis=1)

    def footprint(self):
        return {"n_params": 0, "raw_bytes": 0, "gzip_bytes": 0}


def make_model(context):
    return Additive(context["singles"])
