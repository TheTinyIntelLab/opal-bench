"""Fixed released Opal growth adapter with the shared target calibration."""

from functools import lru_cache
from hashlib import sha256
import json

import numpy as np

from ...opal_v1 import GROWTH_MANIFEST_SHA256, K562_LAB, K562_TASK, k562_method
from ..common import GrowthPredictor


@lru_cache(maxsize=1)
def _load(root):
    from opal import trained_growth as release

    payload = (root / "manifest.json").read_bytes()
    if sha256(payload).hexdigest() != GROWTH_MANIFEST_SHA256:
        raise ValueError("Unexpected Opal v1 growth manifest")
    manifest = json.loads(payload)
    release._require_manifest(manifest)
    record = next(record for record in manifest["tasks"] if record["task"] == K562_TASK)
    checkpoint = release._member(root, record["checkpoint"])
    schema_path = release._member(root, record["schema"])
    if release._sha256(schema_path) != record["schema_sha256"]:
        raise ValueError("Opal v1 K562 schema integrity mismatch")
    with np.load(schema_path, allow_pickle=False) as schema:
        names = release._names(schema["gene_names"])
        dropped = release._names(schema["dropped_names"])
        singles, support, degree = schema["singles"], schema["support"], schema["train_degree"]
    release._require_schema_vectors(names, singles, support, degree)
    if set(dropped) & set(names):
        raise ValueError("Dropped genes overlap the Opal v1 schema")
    model = release.MixedLoader(historical_roots=(checkpoint.parent, root.resolve())).load(
        checkpoint, record["checkpoint_sha256"])
    release._bind_checkpoint(model, singles, support)
    bundle = release.TrainedGrowth(root, manifest, {})
    task = release.TaskModel(bundle, record, model, names, dropped, degree)
    with np.load(checkpoint, allow_pickle=False) as state:
        params = state["model__matrix_upper_bytes"].shape[1] + state["base__coefficient"].size + 1
    return k562_method(task), params


def make_method(train, root):
    if not train.lab.eq(K562_LAB).any():
        return GrowthPredictor(lambda rows: rows.MID.to_numpy())
    factory, params = _load(root)
    model = factory(train)
    empty = train.iloc[:0]
    return GrowthPredictor(lambda rows: model(empty, rows), params)
