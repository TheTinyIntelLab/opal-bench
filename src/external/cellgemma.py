"""CPU growth heads for the registered CellGemma candidates."""

from functools import lru_cache
import hashlib
import json
from zipfile import ZipFile

import numpy as np
import pandas as pd

from .common import GrowthPredictor, assets, linear_embedding, row_weights
from .score import CELLGEMMA, ROOT, digest, load_json
from ..fewshot import ridge

RESPONSE_FEATURES = ("single_norm_lo", "single_norm_hi", "pair_norm", "single_cosine", "nonadditive_norm")
ASSET_FILES = dict(zip(CELLGEMMA, ("cellgemma-token.npz", "cellgemma-prompt.npz", "cellgemma-response.npz"),
                       strict=True))
COHORT_ARCHIVE = ROOT / "leaderboard" / "external-receipts.zip"


@lru_cache(maxsize=1)
def registration():
    receipt = load_json(ROOT / "PREREG_EXTERNAL.sha256.json")["cellgemma"]
    canonical = json.dumps(receipt["protocol"], sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()
    if hashlib.sha256(canonical).hexdigest() != receipt["sha256"]:
        raise ValueError("CellGemma preregistration hash mismatch")
    return receipt


def verify_cohort(data):
    with ZipFile(COHORT_ARCHIVE) as archive:
        review = archive.read("registered/source-review.json")
    expected = json.loads(review)["files"]
    files = {name: digest(data / name) for name in expected}
    if files != expected:
        raise ValueError("CellGemma requires the exact rebuilt cohort from the archived source review")
    return files, hashlib.sha256(review).hexdigest()


def decoder(unit, lab):
    policy = registration()["protocol"]["routes"]["CellGemma-B-response"]
    cell = unit.rsplit("_", 1)[-1].upper()
    if (lab in policy["locked_k562_labs_without_line_in_unit"]
            or (unit == lab and lab in policy["development_k562_labs"])
            or cell in {"K562", "HEL", "MOLM13", "NOMO1", "SET2"}):
        return "k562"
    if cell in {"JURKAT", "GM12878"}:
        return "jurkat"
    return "hepg2" if cell == "HEPG2" else "rpe1"


@lru_cache(maxsize=1)
def _responses():
    with np.load(assets() / ASSET_FILES[CELLGEMMA[2]], allow_pickle=False) as source:
        index = pd.MultiIndex.from_arrays((source["unit"], source["key"]))
        features = source["features"]
    if (not index.is_unique or features.shape != (len(index), len(RESPONSE_FEATURES))
            or not np.isfinite(features).all()):
        raise ValueError("Invalid CellGemma response bank")
    return index, features


def make_method(train, name, config):
    grid = registration()["protocol"]["routes"][name]["grid"]
    if name != CELLGEMMA[2]:
        return linear_embedding(train, ASSET_FILES[name].removesuffix(".npz"), grid[config], include_singles=True)

    index, response = _responses()

    def features(rows):
        positions = index.get_indexer(pd.MultiIndex.from_frame(rows[["unit", "key"]]))
        if (positions < 0).any():
            raise ValueError("CellGemma response bank is missing scorer rows")
        return np.column_stack((response[positions], rows.lo, rows.hi))

    weights = np.sqrt(row_weights(train))
    coef = ridge(weights[:, None] * features(train), weights * (train.y - train.ADD).to_numpy(), grid[config])
    return GrowthPredictor(lambda rows: rows.ADD.to_numpy() + features(rows) @ coef, coef.size)
