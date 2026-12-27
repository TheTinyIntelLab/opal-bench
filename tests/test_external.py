"""Regression tests that use synthetic rows and leave the test tracks sealed."""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest

pytest.importorskip("scipy")
pytest.importorskip("sklearn")

from opal_bench import fewshot
from opal_bench.external.common import GrowthPredictor
from opal_bench.external.normalization import independent_log_fold_change
from opal_bench.external.score import AMENDMENTS, protocol_hash


def test_burgold_correction_preserves_other_locked_rows(tmp_path):
    from tools.prepare_burgold import OUTCOMES, replace_locked_burgold

    assert OUTCOMES == tuple(f"SIDM00136_CPID{number}" for number in (1020, 1023, 1026))
    rows = pd.DataFrame({"lab": ["BURGOLD25", "HAN17"], "key": ["A|B", "A|B"],
                         "sa": [1.0, 2.0], "sb": [2.0, 3.0], "y": [3.0, 4.0]})
    before, after = tmp_path / "original.csv.gz", tmp_path / "corrected.csv.gz"
    rows.to_csv(before, index=False)
    replace_locked_burgold(rows.iloc[:1].assign(sa=-1.0, sb=-2.0, y=-3.0), before, after)
    expected = rows.copy()
    expected.loc[0, ["sa", "sb", "y"]] *= -1
    pd.testing.assert_frame_equal(pd.read_csv(after), expected)


def test_bench_variance_groups_use_cross_line_single_effects():
    from tools.replay_burgold import strata_from_lines

    lines = pd.DataFrame({"key": ["low"] * 2 + ["mid"] * 2 + ["high"] * 2 + ["unknown"],
                          "sa": [1, 1, 0, 2, 0, 20, 0], "sb": [4, 4, 0, 4, 0, 40, 1]})
    assert strata_from_lines(lines).to_dict() == {"low": "low", "mid": "mid", "high": "high"}


def test_cellgemma_report_adds_only_dev_winner_and_checks_mid(tmp_path):
    from opal_bench.external.cellgemma import registration
    from opal_bench.external.score import BUDGETS, CELLGEMMA, write_json
    from tools.external_report import TRACK_NAMES, attach_cellgemma, cellgemma_breakdowns, summarize

    token, prompt, response = CELLGEMMA
    input_receipt = dict(protocol="pinned", files={"data": "unchanged"}, cellgemma_registration=registration()["sha256"],
                         code={}, assets={}, inference_receipt_sha256="gpu")
    for method, values in zip(CELLGEMMA, ([0.9, 0.1, 0.5], [0.9, 0.4, 0.5], [0.9, 0.2, 0.5]), strict=True):
        write_json(tmp_path / f"{method}.selection.json", dict(winner=1, grid_log_ratios=values, inputs=input_receipt))
    write_json(tmp_path / "selection.json", dict(registered=token, route_a=token))
    reference = []
    for split in TRACK_NAMES:
        rows = [dict(split=split, lab="L", unit="U", k=k, draw=0, mid=1.0, model="MID", mse=1.0) for k in BUDGETS]
        reference.extend(rows)
        for method in (token, response):
            report = [dict(row, model=method, mse=0.6, frozen_mse=0.8) for row in rows]
            write_json(tmp_path / f"{split}.{method}.report.1.json", dict(rows=report))
            write_json(tmp_path / f"{split}.{method}.report.1.inputs.json", input_receipt)
            write_json(tmp_path / f"{split}.{method}.footprint.json", {})
        if split != "dev":
            write_json(tmp_path / f"{split}.locked-attempt.json", dict(methods={token: 1, response: 1}))
            write_json(tmp_path / f"{split}.locked-complete.json", dict(completed=[token, response], failed=[]))
    write_json(tmp_path / "variance-strata.json",
               [dict(split=split, unit="U", variance_stratum="Middle") for split in TRACK_NAMES])

    baseline = pd.DataFrame(reference)
    receipts = {split: {"MID": input_receipt} for split in TRACK_NAMES}
    winner, rows, _, _, _, strata = attach_cellgemma(tmp_path, baseline, receipts)
    assert winner == token and set(rows.model) == {token, f"{token} + k-shot"}
    combined = pd.concat([baseline, rows])
    tables = {f"{track}/{k}": summarize(group) for (track, k), group in combined.groupby(["split", "k"])}
    breakdowns = cellgemma_breakdowns(combined, tables, winner, strata, {"L": "Cas9"})
    assert len(breakdowns["technology"]) == len(breakdowns["variance_stratum"]) == 15
    assert breakdowns["adaptation"][1]["zero_shot"] == pytest.approx(0.8)
    assert breakdowns["adaptation"][1]["adapted"] == pytest.approx(0.6)

    baseline.loc[0, "mid"] = 0.9
    with pytest.raises(ValueError, match="registered MID draws"):
        attach_cellgemma(tmp_path, baseline, receipts)


def test_seventeen_labs_resolve_holm_significance_for_full_family():
    from threadpoolctl import threadpool_limits

    from tools.external_report import summarize

    models = {"MID": 1.0, **{f"model{i}": float(i + 2) for i in range(46)}}
    rows = pd.DataFrame([(str(lab), str(lab), 0, name, mse, 1.0)
                         for lab in range(17) for name, mse in models.items()],
                        columns=["lab", "unit", "draw", "model", "mse", "mid"])
    with threadpool_limits(limits=1):
        result = summarize(rows)
    assert len(result["comparisons"]) == 1081
    assert min(pair["p_holm"] for pair in result["comparisons"]) == 1081 / 2**16


def test_doubles_cannot_affect_single_normalization():
    initial = np.array([[100, 120], [75, 40], [110, 90]])
    final = np.array([[105, 130], [50, 30], [90, 105]])
    reference = np.array([True, True, False])
    original = independent_log_fold_change(initial, final, reference)
    final[-1] *= 1000
    changed = independent_log_fold_change(initial, final, reference)
    np.testing.assert_array_equal(original[reference], changed[reference])
    assert changed[-1] != original[-1]


def test_count_rebuild_uses_fixed_coverage_and_unordered_replicate_pairs():
    from tools.prepare_count_screens import by_controls, normalize_unit

    first = pd.Series(["C", "A", "B", "A", "B", "C"])
    second = pd.Series(["C", "C", "C", "B", "A", "A"])
    constructs = by_controls(first, second, {"C"}, True)
    initial = np.array([[100.0], [70], [70], [50], [50], [5]])
    final = np.array([[70, 90], [30, 40], [35, 30], [10, 25], [15, 5], [100, 50]])
    original, audit = normalize_unit(initial, final, *constructs)
    initial[3:5] = 1_000.5
    final[3:5] *= 1_000
    changed, _ = normalize_unit(initial, final, *constructs)
    pd.testing.assert_frame_equal(original[["a", "b", "sa", "sb"]], changed[["a", "b", "sa", "sb"]])
    assert not original.y.equals(changed.y)
    assert audit["pairs"] == 1 and audit["noise_mse"] > 0


def test_development_assembly_preserves_historical_lab_scale(tmp_path, monkeypatch):
    from tools import assemble_external_cohort

    monkeypatch.setattr(assemble_external_cohort, "ROOT", tmp_path)
    (tmp_path / "leaderboard").mkdir()
    pd.DataFrame([{"split": "dev", "lab": "L", "unit": "L"}]).to_csv(
        tmp_path / "leaderboard" / "rows.csv.gz", index=False,
    )
    rows = pd.DataFrame([{"lab": "L", "unit": unit, "a": "A", "b": f"B{i}", "key": f"A|B{i}",
                          "sa": effect, "sb": effect, "y": effect, "scale_c": scale}
                         for i in range(51) for unit, effect, scale in (("first", 0.5, 2), ("second", 1.5, 6))])
    path = tmp_path / "lines.csv"
    rows.to_csv(path, index=False)
    assemble_external_cohort.assemble("dev", [path], tmp_path)
    aggregate = pd.read_csv(tmp_path / "bench_pairs.csv.gz")
    assert len(aggregate) == 51 and aggregate.n_lines.eq(2).all()
    np.testing.assert_array_equal(aggregate[["sa", "sb", "y"]], 1.25)


@pytest.mark.parametrize("cell", ["OVCAR8", "CELL"])
def test_slkb_import_uses_count_tables_and_registered_units(tmp_path, cell):
    from contextlib import closing
    import sqlite3
    from zipfile import ZipFile

    from tools.prepare_slkb import import_count_tables, rebuild

    archive = tmp_path / "SQL_Dumps.zip"
    with ZipFile(archive, "w") as bundle:
        bundle.writestr("SQL_Dumps/SLKB-sqlite3_dump.sql", f"""
CREATE TABLE cdko_experiment_design
(sgRNA_id INTEGER PRIMARY KEY, sgRNA_target_name TEXT);
CREATE TABLE cdko_sgrna_counts
(guide_1_id INTEGER, guide_2_id INTEGER, target_type TEXT, T0_counts TEXT, TEnd_counts TEXT,
 study_origin TEXT, cell_line_origin TEXT);
CREATE TABLE cdko_original_sl_results (score NUMERIC);
INSERT INTO "cdko_experiment_design" VALUES (1,'CONTROL'), (2,'A'), (3,'B');
INSERT INTO "cdko_sgrna_counts" VALUES
(1,1,'Control','100;NaN','100;100','26864203','{cell}'),
(1,2,'Single','100;NaN','50;60','26864203','{cell}'),
(3,1,'Single','100;NaN','65;55','26864203','{cell}'),
(3,2,'Dual','100;NaN','20;30','26864203','{cell}'),
(3,2,'Dual','100;NaN','20;NaN','26864203','{cell}');
INSERT INTO cdko_original_sl_results VALUES (999);
""")
    with closing(sqlite3.connect(":memory:")) as database:
        import_count_tables(archive, database)
        if cell == "CELL":
            with pytest.raises(ValueError, match="Incomplete active replicate counts"):
                list(rebuild(database, {"26864203": "WONG16"}))
            return
        [(lab, unit, pairs, audit)] = list(rebuild(database, {"26864203": "WONG16"}))
    assert (lab, unit) == ("WONG16", "WONG16|OVCAR8")
    assert pairs[["a", "b"]].values.tolist() == [["A", "B"]]
    assert audit["endpoint_replicates"] == 2 and audit["noise_mse"] > 0
    assert audit["dropped_incomplete_constructs"] == {"Dual": 1}


def test_abbvie_rebuild_rejects_normalized_abundances(tmp_path):
    from tools.prepare_count_screens import screen_units

    rows = pd.DataFrame({"Construct": ["NTC:NTC", "NTC:A", "B:NTC", "B:A"]})
    for line in ("H1299", "MDAMB231"):
        for replicate in range(1, 4):
            rows[f"{line}_pDNA_R{replicate}"] = [100.0, 100, 100, 100]
            rows[f"{line}_R{replicate}"] = [100, 60, 65, 35]
    path = tmp_path / "counts.csv"
    rows.to_csv(path, index=False)
    assert [unit for unit, _ in screen_units("ABBVIE25", path, [])] == ["ABBVIE25_H1299", "ABBVIE25_MDAMB231"]
    rows.loc[3, "H1299_pDNA_R1"] = 99.5
    rows.to_csv(path, index=False)
    with pytest.raises(ValueError, match="original nonnegative integer read counts"):
        list(screen_units("ABBVIE25", path, []))


def test_external_report_status_requires_both_prediction_variants():
    from tools.external_report import model_status

    pilot = {f"dev/{k}": {"scores": [{"model": "MID"}]} for k in (0, 5, 10, 20, 50)}
    locks = {"test": {"attempt": {"methods": {"MID": 0}}, "completion": None}}
    status = model_status(("MID",), pilot, {}, locks, {}, {})["MID"]
    assert status == {"pilot": "Incomplete score coverage", "dev": "Pending",
                      "test": "Attempt incomplete", "fresh": "Pending"}
    for key, report in pilot.items():
        if key != "dev/0":
            report["scores"].append({"model": "MID + k-shot"})
    assert model_status(("MID",), pilot, {}, locks, {}, {})["MID"]["pilot"] == "Scored"


def test_external_report_rejects_mixed_artifact_receipts(tmp_path):
    import json

    from tools.external_report import load_runs

    for method, data_hash in (("MID", "a"), ("ADD", "b")):
        path = tmp_path / f"dev.{method}.report.0.json"
        path.write_text(json.dumps({"rows": [{"model": method, "split": "dev", "k": 0,
                                             "mse": 1, "frozen_mse": 1}]}), encoding="utf-8")
        path.with_suffix(".inputs.json").write_text(
            json.dumps({"protocol": "x", "files": {"bench_pairs.csv.gz": data_hash}}), encoding="utf-8",
        )
    with pytest.raises(ValueError, match="different cohorts or protocols"):
        load_runs(tmp_path, {"dev"})


def test_full_launcher_validates_inputs_and_runs_tracks_in_order(tmp_path, monkeypatch):
    from tools import run_external_comparison as launcher

    data, pilot, output = [tmp_path / name for name in ("data", "pilot", "output")]
    data.mkdir()
    pilot.mkdir()
    review_path = tmp_path / "review.json"
    args = ["--data", str(data), "--output", str(output), "--pilot-runs", str(pilot), "--review", str(review_path)]
    with pytest.raises(SystemExit):
        launcher.main(args)
    assert not output.exists()

    hashes = {}
    for name in (launcher.TRAINING_FILE, *launcher.TRACK_FILES.values()):
        path = data / name
        path.write_text(name, encoding="utf-8")
        hashes[name] = launcher.score.digest(path)
    launcher.score.write_json(review_path, {"review_mode": launcher.REVIEW_MODE,
                                            "timestamp_ist": "2026-11-28T16:00:00+05:30", "files": hashes})
    monkeypatch.setattr(launcher.score, "_verify_locked_cohort", lambda *_: None)
    seen = []

    def run(command, *, check):
        assert check
        if "--split" not in command:
            seen.append("report")
            assert Path(command[command.index("--out") + 1]) == output / "report" / "LEADERBOARD.md"
            assert Path(command[command.index("--json") + 1]) == output / "report" / "external-results.json"
            return
        split = command[command.index("--split") + 1]
        seen.append(split)
        methods = [command[i + 1] for i, item in enumerate(command) if item == "--method"]
        assert len(methods) == 24
        if split == "dev":
            output.mkdir()
            for name in methods:
                launcher.score.write_json(output / f"{name}.selection.json", {"inputs": {
                    "protocol": launcher.score.protocol_hash(), "files": {launcher.TRAINING_FILE: hashes[launcher.TRAINING_FILE]},
                    "code": {"source": "sha"}, "assets": {},
                }})
        else:
            manifest = launcher.score.load_json(output / f"{split}.manifest.json")
            assert manifest["review_mode"] == launcher.REVIEW_MODE
            assert manifest["review_sha256"] == launcher.score.digest(review_path)
            assert manifest["files"][launcher.TRACK_FILES[split]] == hashes[launcher.TRACK_FILES[split]]

    monkeypatch.setattr(launcher.subprocess, "run", run)
    launcher.main(args)
    assert seen == ["dev", "test", "fresh", "report"]


def test_external_draws_cover_budgets_and_disjoint_pairs():
    screen = pd.DataFrame(index=range(52))
    seed = lambda k, draw: fewshot.mseed("synthetic", k, draw)
    draws = list(fewshot.draws(screen, "dev", seed, budgets=(0, 5, 10, 20, 50), repeats=2))
    assert len(draws) == 9
    for k, _, mask in draws:
        assert mask.sum() == k
        assert set(screen[mask].index).isdisjoint(screen[~mask].index)


def test_factory_and_predictor_receive_only_declared_columns(monkeypatch):
    screen = fewshot._basic(pd.DataFrame({
        "a": ["A", "A"], "b": ["B", "C"], "sa": [-1.0, -1.0], "sb": [-2.0, -3.0],
        "y": [-1.0, -2.0], "lab": ["lab", "lab"], "unit": ["lab", "lab"], "key": ["A|B", "A|C"],
        "outcome_stat": [4.0, 5.0],
    }))
    monkeypatch.setattr(fewshot, "units", lambda *args: iter([("lab", "lab", screen, screen, lambda k, r: 0)]))
    monkeypatch.setitem(fewshot.SPLITS, "dev", {"ks": (0, 1), "draws": 1})

    def method(train):
        assert list(train) == fewshot.PREDICTOR_COLUMNS + ["y"]

        def predict(cal, ev):
            assert "y" not in ev
            assert "outcome_stat" not in cal
            assert set(cal.key).isdisjoint(ev.key)
            return ev.MID
        return predict

    assert len(fewshot.run("dev", {"test": method}, with_builtin=False)) == 2


def test_zero_shot_and_frozen_predictions_are_identical():
    rows = fewshot._basic(pd.DataFrame({"sa": [-0.2, -0.5, -0.8], "sb": [-0.5, 0.2, 0.1],
                                       "y": [-1.0, -1.0, -1.0]}))
    learner = GrowthPredictor(lambda query: query.MID.to_numpy())
    frozen, zero_shot = learner.predict_both(rows.iloc[:0], rows)
    np.testing.assert_array_equal(frozen, zero_shot)
    frozen_with_cal, adapted = learner.predict_both(rows.iloc[:1], rows.iloc[1:])
    np.testing.assert_array_equal(frozen[1:], frozen_with_cal)
    assert not np.allclose(frozen_with_cal, adapted)


def test_preregistration_receipt_matches_bytes():
    assert len(protocol_hash()) == 64
    assert all(len(protocol_hash(document)) == 64 for document in AMENDMENTS)


def test_genepert_cached_lab_moments_match_direct_ridge(monkeypatch):
    from opal_bench.external.common import linear_embedding
    from opal_bench.external.genepert import make_dev_factory

    genes = pd.Index(["A", "B", "C"])
    embeddings = np.array([[0.2, 0.5], [-0.25, 0.6], [0.8, -0.5]], dtype=np.float32)
    monkeypatch.setattr("opal_bench.external.common.bank", lambda _: (genes, embeddings))
    rows = fewshot._basic(pd.DataFrame({
        "a": ["A", "A", "B", "B", "A", "A"], "b": ["B", "C", "C", "C", "B", "C"],
        "key": ["A|B", "A|C", "B|C", "B|C", "A|B", "A|C"],
        "sa": [-0.3, -0.3, -0.2, -0.3, -0.2, -0.4], "sb": [-0.2, -0.6, -0.6, -0.5, -0.3, -0.4],
        "y": [-0.9, -1.1, -0.6, -0.7, -0.8, -0.5], "lab": ["L1", "L1", "L1", "L2", "L3", "L3"],
    }))
    config = (0, 10.0)
    cached = make_dev_factory(config)
    report = make_dev_factory(config, reuse_points=True)
    for held in rows.lab.unique():
        train = rows[rows.lab.ne(held)]
        direct = linear_embedding(train, "genept", config, project=False)
        np.testing.assert_allclose(cached(train).point(rows), direct.point(rows), rtol=1e-12)
        reported = report(train)
        np.testing.assert_allclose(reported.point(rows.iloc[:3]), direct.point(rows.iloc[:3]), rtol=1e-12)
        np.testing.assert_allclose(reported.point(rows), direct.point(rows), rtol=1e-12)


def test_opal_v1_uses_mid_when_source_lab_is_held_out():
    from pathlib import Path

    from opal_bench.external.opal_v1 import make_method

    rows = fewshot._basic(pd.DataFrame({"lab": ["OTHER"], "sa": [-1.0], "sb": [-2.0], "y": [-1.0]}))
    predictor = make_method(rows, Path("absent"))
    np.testing.assert_array_equal(predictor.point(rows), rows.MID.to_numpy())
