"""Synthetic-only coverage for the post-registration external adapters."""

from importlib import import_module
import json
from itertools import combinations

import numpy as np
import pandas as pd
import pytest

pytest.importorskip("scipy")
pytest.importorskip("sklearn")

from threadpoolctl import threadpool_limits

from opal_bench import fewshot
from opal_bench.external import ae_multifm_ridge, common, gain_mlp, paralogmap_rf, pilsl, tl_igenecombo, txpert_kg
from opal_bench.external.score import ADAPTERS, ADDITIONS, METHODS, _factory, main


@pytest.fixture(scope="module")
def frontier_data(tmp_path_factory):
    root = tmp_path_factory.mktemp("frontier-assets")
    genes = [f"G{i:02}" for i in range(60)]
    rng = np.random.default_rng(371)
    pairs = list(combinations(genes, 2))
    first, second = zip(*pairs, strict=True)
    for name, subset in (("string", slice(None, None, 7)), ("go", slice(1, None, 11))):
        edges = pd.DataFrame({"a": first[subset], "b": second[subset],
                              "weight": rng.uniform(0.3, 1.0, len(first[subset]))})
        edges.to_csv(root / f"{name}.tsv.gz", sep="\t", index=False)
    pd.DataFrame({"a": first[::13], "b": second[::13], "identity": rng.uniform(20, 90, len(first[::13]))}
                 ).to_csv(root / "paralogs.tsv.gz", sep="\t", index=False)
    for name, column, count in (("go-terms", "term", 35), ("corum", "complex", 20)):
        records = [(gene, f"{column}{k}") for gene in genes for k in rng.choice(count, size=4, replace=False)]
        pd.DataFrame(records, columns=["gene", column]).to_csv(root / f"{name}.tsv.gz", sep="\t", index=False)
    for i, name in enumerate(("genept", "geneformer-104m", "scgpt-human")):
        covered = genes[i:len(genes) - 4 + i]
        np.savez(root / f"{name}.npz", genes=np.array(covered),
                 embedding=rng.standard_normal((len(covered), 68 + i)).astype(np.float32))

    tables = []
    for lab in ("lab-a", "lab-b", "lab-c"):
        # Reuse keys across labs with different singles. Include the same pair
        # of absent genes in each lab to exercise the zero-row path.
        lab_pairs = [pairs[i] for i in rng.choice(len(pairs), size=299, replace=False)] + [("X", "Y")]
        a, b = zip(*lab_pairs, strict=True)
        sa, sb = rng.normal(-0.5, 0.25, (2, len(lab_pairs)))
        rows = fewshot._basic(pd.DataFrame(dict(lab=lab, unit=lab, key=[f"{u}|{v}" for u, v in lab_pairs],
                                                a=a, b=b, sa=sa, sb=sb)))
        rows["y"] = rows.MID + 0.3 + 0.6 * rows.hi + rng.normal(0, 0.08, len(rows))
        tables.append(rows)
    return root, pd.concat(tables[:2], ignore_index=True), tables[2]


@pytest.fixture
def frontier(frontier_data, monkeypatch):
    root, train, screen = frontier_data
    monkeypatch.setenv("OPAL_BENCH_EXTERNAL_ASSETS", str(root))
    caches = (common.bank, common.graph, paralogmap_rf.memberships, paralogmap_rf._pair_store,
              ae_multifm_ridge._banks, txpert_kg._embeddings, pilsl._node_features)
    for cached in caches:
        cached.cache_clear()
    tl_igenecombo._SOURCE_MODELS.clear()
    with threadpool_limits(limits=1):
        yield root, train, screen
    for cached in caches:
        cached.cache_clear()
    tl_igenecombo._SOURCE_MODELS.clear()


@pytest.mark.parametrize(("name", "config_idx"), [(name, i) for name in ADDITIONS for i in range(3)])
def test_frontier_prediction(frontier, monkeypatch, name, config_idx):
    _, train, screen = frontier
    if name == "scLAMBDA-fitness":
        pytest.importorskip("torch")
    if name == "TL-iGeneCombo":
        pytest.importorskip("lightgbm")

    factory = _factory(name, config_idx, "dev", "select")
    predictor = factory(train)
    module = import_module(f"opal_bench.external.{ADDITIONS[name]}")
    if name == "PiLSL-GNN":
        module = gain_mlp
    monkeypatch.setattr(module, "memoise", lambda compute: compute)
    direct = factory(train)

    cal = screen.iloc[:30]
    ev = screen.iloc[30:].drop(columns="y")
    frozen, adapted = predictor.predict_both(cal.iloc[:0], ev)
    assert frozen.shape == (len(ev),)
    assert np.isfinite(frozen).all()
    np.testing.assert_array_equal(frozen, adapted)
    np.testing.assert_allclose(frozen, direct.point(ev), rtol=1e-6, atol=1e-7)

    # Reorder cached and new rows together, and ask for a repeated key.
    mixed = pd.concat((ev.iloc[::-1], cal.iloc[:4].drop(columns="y"), ev.iloc[:1]))
    np.testing.assert_allclose(predictor.point(mixed), direct.point(mixed), rtol=1e-6, atol=1e-7)
    frozen, adapted = predictor.predict_both(cal, ev)
    assert np.isfinite(adapted).all()
    assert not np.allclose(frozen, adapted)
    np.testing.assert_allclose(adapted, direct(cal, ev), rtol=1e-6, atol=1e-7)
    assert predictor.params > 0
    json.dumps(predictor.params)  # the worker writes this count to its JSON footprint
    assert predictor.calibration_params == (8 if name == "TL-iGeneCombo" else 6)


def test_frontier_registry(frontier):
    root, _, _ = frontier
    assert len(ADDITIONS) == 7
    assert ADDITIONS.keys().isdisjoint(METHODS)
    assert ADAPTERS == {**METHODS, **ADDITIONS}
    for path in ADDITIONS.values():
        module = import_module(f"opal_bench.external.{path}")
        assert len(module.CONFIGS) == 3
        assert module.make_method.__defaults__ == (module.CONFIGS[1],)
        assert module.ASSETS and all((root / asset).is_file() for asset in module.ASSETS)


@pytest.mark.parametrize("split", ["test", "fresh"])
def test_frontier_rejects_locked_scoring(tmp_path, capsys, split):
    output = tmp_path / "uncreated"
    with pytest.raises(SystemExit) as rejected:
        main(["--split", split, "--method", "ParalogMap-RF", "--output", str(output)])
    assert rejected.value.code == 2
    assert "needs a preregistration amendment before locked scoring" in capsys.readouterr().err
    assert not output.exists()


def test_pair_annotations_are_symmetric_and_leave_singles_uncached(frontier):
    _, _, screen = frontier
    pair = screen.iloc[[0, -1]].drop(columns="y")
    original = paralogmap_rf.pair_features(pair)
    assert np.any(original[0, :-3])
    np.testing.assert_array_equal(original[1, :-3], 0)
    switched = pair.assign(a=pair.b, b=pair.a, key="reverse-" + pair.key)
    np.testing.assert_array_equal(original, paralogmap_rf.pair_features(switched))
    modified = paralogmap_rf.pair_features(pair.assign(lo=pair.lo - 1))
    np.testing.assert_array_equal(original[:, :-3], modified[:, :-3])
    np.testing.assert_allclose(original[:, -3] - 1, modified[:, -3])


def test_training_helpers_handle_degenerate_residuals(frontier):
    _, train, _ = frontier
    flat = train.assign(y=train.MID)
    sd, mean = common.residual_scales(flat)
    np.testing.assert_array_equal(sd, 1)
    assert mean == 1
    rng = common.balanced_sample(train, per_lab=20)
    assert train.iloc[rng].groupby("lab").size().to_dict() == {"lab-a": 20, "lab-b": 20}
    second = train[train.lab.eq("lab-b")]
    np.testing.assert_array_equal(train.iloc[rng].query("lab == 'lab-b'").index,
                                  second.iloc[common.balanced_sample(second, per_lab=20)].index)


def test_tl_sources_reuse_only_matching_training_labs(frontier):
    pytest.importorskip("lightgbm")
    _, train, screen = frontier
    left = train[train.lab.eq("lab-a")]
    right = train[train.lab.eq("lab-b")]
    config = tl_igenecombo.CONFIGS[1]
    first = tl_igenecombo.make_method(train)
    cached = tl_igenecombo._SOURCE_MODELS
    left_key, right_key = ("lab-a", config, len(left)), ("lab-b", config, len(right))

    ev = screen.drop(columns="y")
    expected = first.point(ev)
    cached.clear()
    np.testing.assert_array_equal(expected, tl_igenecombo.make_method(train).point(ev))
    left_model, right_model = cached[left_key][1], cached[right_key][1]

    new_fold = pd.concat((right, screen), ignore_index=True)
    tl_igenecombo.make_method(new_fold)
    assert cached[left_key][1] is left_model
    assert cached[right_key][1] is right_model

    changed = pd.concat((left, right.assign(y=right.y + 0.5)), ignore_index=True)
    tl_igenecombo.make_method(changed)
    assert cached[left_key][1] is left_model
    assert cached[right_key][1] is not right_model
