# SPDX-License-Identifier: GPL-3.0-only
"""Regression tests for scorer isolation, input hashing, calibration isolation, and schema rigor."""

import copy
import importlib.util
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from submissions.validate_submission import check_training, validate_numerical_environment, validate_schema


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def test_growth_scorer_strips_outcomes_and_validates_zeroshot():
    sb = _load_module("gb_score_blind", ROOT / "tracks/growth-blind/score_blind.py")
    df = pd.DataFrame({
        "lab": ["L1"] * 12,
        "a": [f"G{i}" for i in range(12)],
        "b": [f"H{i}" for i in range(12)],
        "key": [f"G{i}|H{i}" for i in range(12)],
        "sa": np.linspace(-1.0, 0.5, 12),
        "sb": np.linspace(-0.5, 1.0, 12),
        "y": np.linspace(-1.2, 0.8, 12),
    })
    df = sb.add_basic(df)
    splits = {
        "split_salt": "test-salt",
        "budgets_headline": [5],
        "draws_per_budget": 2,
        "held_labs": ["L1"],
    }
    prereg_sha = {
        "preregistration_sha256": "0" * 64,
        "files": {"splits.json": "1" * 64, "bench_pairs.csv.gz": "2" * 64},
    }

    def strict_factory(lab, D_screen):
        assert "y" not in D_screen.columns, "Outcome column y leaked into screen factory"
        def predict(cal, ev):
            assert "y" not in ev.columns, "Outcome column y leaked into evaluation frame"
            if len(cal) > 0:
                assert "y" in cal.columns
            return ev["MID"].to_numpy(dtype=np.float64)
        return predict

    rec = sb.score_entrant(
        "STRICT_TEST", "test", strict_factory, {"L1": df}, splits, prereg_sha,
        {"n_params": 0, "raw_bytes": 0, "gzip_bytes": 0}, 0.0, observed_data_sha256="a" * 64,
    )
    assert rec["data_sha256"] == "a" * 64
    assert rec["symmetry_max_diff"] == 0.0
    validate_numerical_environment(rec["numerical_environment"])

    # Bad zero-shot shape or NaN must raise ValueError even under -O
    def bad_k0_factory(lab, D_screen):
        return lambda cal, ev: np.full(len(ev), np.nan)

    with pytest.raises(ValueError, match="invalid zero-shot"):
        sb.score_entrant(
            "BAD_K0", "test", bad_k0_factory, {"L1": df}, splits, prereg_sha,
            {"n_params": 0, "raw_bytes": 0, "gzip_bytes": 0}, 0.0,
        )


def test_emeraldbay_outcome_isolation_and_calibration_deepcopy():
    eb_dir = ROOT / "tracks/emeraldbay-chem"
    if str(eb_dir) not in sys.path:
        sys.path.insert(0, str(eb_dir))
    _stub_missing_rdkit()
    eb_data = _load_module("eb_data_test", eb_dir / "eb_data.py")

    rec = {
        "context": "CL1", "drug_a": "A", "dose_a": 1.0, "drug_b": "B", "dose_b": 1.0,
        "y_a": np.array([1.0, 2.0]), "y_b": np.array([0.5, -0.5]), "y": np.array([1.5, 1.5]),
    }
    stripped = eb_data.strip_outcome_records([rec])
    assert "y" not in stripped[0]
    assert "y" in rec  # original unchanged

    class DummyDS:
        n_genes = 2
        genes = ["G1", "G2"]
        singles = {}
        singles_by_drug = {}
        controls = {}
        matched = [rec]
        unmatched_dose = [rec]
        means = np.zeros((2, 2))
        def estimate_single(self, *a, **kw):
            return np.zeros(2)

    view = eb_data.DatasetPublicView(DummyDS())
    assert view.n_genes == 2
    assert not hasattr(view, "matched")
    assert not hasattr(view, "unmatched_dose")
    assert not hasattr(view, "means")

    # Non-assert shape/finiteness validation
    with pytest.raises(ValueError, match="Invalid preds"):
        eb_data.score_predictions([rec], np.array([[np.nan, 0.0]]))

    # Verify deepcopy calibration isolation prevents state carryover on stateful models
    class StatefulModel:
        def __init__(self):
            self.seen = 0
        def adapt(self, sup):
            self.seen += len(sup)
        def predict(self, qry):
            return np.full((len(qry), 2), float(self.seen))

    base = StatefulModel()
    m1 = copy.deepcopy(base)
    m1.adapt([rec, rec])
    m2 = copy.deepcopy(base)
    m2.adapt([rec])
    assert m1.predict(stripped)[0, 0] == 2.0
    assert m2.predict(stripped)[0, 0] == 1.0
    assert base.seen == 0


def test_max_abs_opposite_ties_average_and_do_not_depend_on_input_order():
    from opal_bench.pair_rules import max_abs

    tiny = np.nextafter(0.0, 1.0)
    a = np.array([-3.0, 4.0, -6.0, 2.0, 0.0, -5.0, tiny, -tiny, tiny])
    b = np.array([3.0, -4.0, -2.0, 5.0, 0.0, -5.0, tiny, -tiny, -tiny])
    expected = np.array([0.0, 0.0, -6.0, 5.0, 0.0, -5.0, tiny, -tiny, 0.0])
    np.testing.assert_array_equal(max_abs(a, b), expected)
    np.testing.assert_array_equal(max_abs(b, a), expected)


def test_emeraldbay_full_resource_scope(tmp_path, monkeypatch):
    eb_dir = ROOT / "tracks/emeraldbay-chem"
    _stub_missing_rdkit()
    monkeypatch.syspath_prepend(str(eb_dir))
    harness = _load_module("eb_harness_resource_test", eb_dir / "harness.py")
    data = tmp_path / "data.npz"
    split = tmp_path / "split.json"
    prereg = tmp_path / "prereg.json"
    data.write_bytes(b"fixture")
    split.write_bytes(b"{}")
    prereg.write_text(json.dumps({
        "data_npz_sha256": harness.sha256_file(data),
        "splits_sha256": harness.sha256_file(split),
    }), encoding="utf-8")
    monkeypatch.setattr(harness, "DATA_NPZ", data)
    monkeypatch.setattr(harness, "SPLITS_JSON", split)
    monkeypatch.setattr(harness, "PREREG_JSON", prereg)
    monkeypatch.setattr(harness, "DatasetPublicView", lambda ds: ds)
    monkeypatch.setattr(harness, "_add_anchor_preds", lambda *_: None)
    monkeypatch.setattr(harness, "score_predictions", lambda *args, **kwargs: {"mse_ratio_vs_ADD": 1.0})
    monkeypatch.setattr(harness, "get_peak_ram_mb", lambda: 10.0)
    monkeypatch.setattr(harness, "FEWSHOT_KS", [0, 2])
    monkeypatch.setattr(harness, "_deterministic_fewshot_splits", lambda records, k: [(records[:k], records[k:])])

    def row(a, b, dev=False):
        return {"context": "DEV" if dev else "SEALED", "is_dev": dev, "family": a,
                "drug_a": a, "drug_b": b, "dose_a": 1.0, "dose_b": 1.0, "y": np.array([0.0])}

    class Dataset:
        n_genes = 1
        matched = [row("A", "B", True), row("C", "D", True), row("A", "B"), row("C", "D"), row("A", "B")]
        unmatched_dose = [row("A", "D")]

    tick = 0.0

    class Model:
        def __init__(self, ds):
            nonlocal tick
            tick += 1.0
            self.n = 1

        def fit(self, records):
            nonlocal tick
            tick += 2.0

        def adapt(self, records):
            nonlocal tick
            tick += 3.0
            self.n += len(records)

        def predict(self, records):
            nonlocal tick
            tick += 4.0
            assert all("y" not in r for r in records)
            return np.zeros((len(records), 1))

        def footprint(self):
            return {"n_params": self.n, "raw_bytes": 8 * self.n, "gzip_bytes": 8 * self.n}

    monkeypatch.setattr(harness.time, "process_time", lambda: tick)
    result = harness.evaluate_entrant("FIXTURE", Model, Dataset(), split="sealed")
    validate_numerical_environment(result["numerical_environment"])
    fp = result["footprint"]
    assert fp["construct_cpu_s"] == 8.0
    assert fp["fit_cpu_s"] == 16.0
    assert fp["adapt_cpu_s"] == 3.0
    assert fp["infer_cpu_s"] == 36.0
    assert fp["infer_pairs"] == 14
    assert fp["total_cpu_s"] == 71.0  # includes the two pair-order checks
    assert (fp["n_params"], fp["raw_bytes"], fp["gzip_bytes"]) == (3, 24, 24)
    monkeypatch.setattr(harness, "CAP_CPU_S", 2.0)
    with pytest.raises(RuntimeError, match="compute cap exceeded"):
        harness.evaluate_entrant("FIXTURE", Model, Dataset(), split="sealed")


def test_dataset_hash_mismatch_rejected(tmp_path):
    sb = _load_module("gb_score_blind_hash", ROOT / "tracks/growth-blind/score_blind.py")
    ns = _load_module("nm_scorer_hash", ROOT / "tracks/norman-expression/scorer.py")

    fake_csv = tmp_path / "bench_pairs.csv"
    fake_csv.write_text("lab,a,b,sa,sb,y\nL1,G1,G2,-0.1,-0.2,-0.3\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Dataset SHA-256 mismatch"):
        sb.verify_and_load_data(
            {"data_file": str(fake_csv)},
            {"files": {"bench_pairs.csv.gz": "0" * 64}},
            data_path=fake_csv,
        )

    fake_npz = tmp_path / "norman.npz"
    np.savez(fake_npz, singles=np.zeros((2, 2)), control=np.zeros(2), control_sd=np.ones(2),
             single_n_cells=np.ones(2, dtype=np.int32), targets=np.array(["A", "B"]),
             genes=np.array(["g1", "g2"]), gene_symbols=np.array(["G1", "G2"]),
             pairs=np.array([[0, 1]]), doubles=np.zeros((1, 2)))
    with pytest.raises(ValueError, match="Norman dataset SHA-256 mismatch"):
        ns.load_context_and_truth(expected_data_sha256="0" * 64, data_path=fake_npz)


def test_norman_rejects_impossible_pair_indices_and_bad_semver():
    manifest = {
        "schema_version": "1.0.0",
        "entrant_name": "test-entrant",
        "version": "1.0.0",
        "track": "norman-expression",
        "adapter": "adapter.py",
        "entrypoint": "make_model",
        "code_license": "GPL-3.0-only",
        "restricted_data_included": False,
        "training_data": [{
            "name": "Norman 2019 K562",
            "source": "GSE133344",
            "license": "CC0-1.0",
            "labs": [],
            "genes": [],
            "pairs": [],
            "cell_lines": [],
            "pair_indices": [9999],
            "scope": "enumerated",
        }],
        "external_assets": [],
        "files": {"adapter.py": "a" * 64},
    }
    validate_schema("submission", manifest)
    with pytest.raises(ValueError, match="Unknown Norman pair_indices"):
        check_training(manifest, ROOT)

    for bad_ver in ("1.0.0-01", "1.0.0-", "1.0.0+", "01.0.0"):
        bad = dict(manifest, version=bad_ver)
        with pytest.raises(ValueError):
            validate_schema("submission", bad)


def test_combined_qualification_fields_and_counterexamples():
    board = json.loads((ROOT / "tracks/combined_leaderboard.json").read_text(encoding="utf-8"))
    by_name = {r["model"]: r for r in board["eligible"] + board["unqualified"]}
    assert by_name["Opal v2"]["qualification_status"] == "qualified_legacy_symmetry"
    assert by_name["Opal v2"]["growth_zeroshot_geom_ratio"] < 1.0
    assert by_name["MAX_ABS"]["growth_zeroshot_geom_ratio"] > 1.0
    assert by_name["ADD"]["qualification_status"] == "below_emeraldbay_floor"


def _stub_missing_rdkit():
    # CI installs only the core and test extras, so rdkit is absent there.
    # The helpers under test never build drug features, so a stub keeps the import working.
    try:
        import rdkit  # noqa: F401
    except ModuleNotFoundError:
        import sys
        import types
        rdkit = types.ModuleType('rdkit')
        chem = types.ModuleType('rdkit.Chem')
        chem.Descriptors = types.ModuleType('rdkit.Chem.Descriptors')
        chem.rdFingerprintGenerator = types.ModuleType('rdkit.Chem.rdFingerprintGenerator')
        rdkit.Chem = chem
        sys.modules.update({'rdkit': rdkit, 'rdkit.Chem': chem,
                            'rdkit.Chem.Descriptors': chem.Descriptors,
                            'rdkit.Chem.rdFingerprintGenerator': chem.rdFingerprintGenerator})
