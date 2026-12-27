"""Regenerate the published comparison from the files in the checkout."""

import json
import math
import subprocess
import sys
from itertools import combinations
from pathlib import Path

import pytest


def assert_report_equal(actual, expected, path="results"):
    """Keep report structure exact while allowing floating-point roundoff."""
    assert type(actual) is type(expected), path
    if isinstance(expected, dict):
        assert actual.keys() == expected.keys(), path
        for key in expected:
            assert_report_equal(actual[key], expected[key], f"{path}.{key}")
    elif isinstance(expected, list):
        assert len(actual) == len(expected), path
        for index, (value, reference) in enumerate(zip(actual, expected)):
            assert_report_equal(value, reference, f"{path}[{index}]")
    elif isinstance(expected, float):
        assert actual == pytest.approx(expected, rel=1e-12, abs=1e-15), path
    else:
        assert actual == expected, path


def test_report_comparison_allows_roundoff():
    assert_report_equal({"scores": [0.1 + 0.2]}, {"scores": [0.3]})


@pytest.mark.parametrize("actual", [
    {"scores": [0.300001]},
    {"scores": ["0.3"]},
    {"scores": []},
    {"other": [0.3]},
])
def test_report_comparison_rejects_changes(actual):
    with pytest.raises(AssertionError):
        assert_report_equal(actual, {"scores": [0.3]})


def test_reproduce_external_leaderboard(tmp_path):
    root = Path(__file__).resolve().parents[1]
    subprocess.run([sys.executable, "-m", "tools.reproduce_external_report", "--output", str(tmp_path)],
                   cwd=root, check=True)
    name = "LEADERBOARD.md"
    expected = (root / "leaderboard" / name).read_text(encoding="utf-8")
    assert (tmp_path / name).read_text(encoding="utf-8") == expected, name

    results = json.loads((tmp_path / "external-results.json").read_text(encoding="utf-8"))
    expected_results = json.loads((root / "leaderboard/external-results.json").read_text(encoding="utf-8"))
    assert_report_equal(results, expected_results)
    for table in results["registered"].values():
        ranks = {}
        for row in table["scores"]:
            value = f"{row['ratio']:.3f}"
            assert row["rank"] == ranks.setdefault(value, row["rank"])
    for split in ("test", "fresh"):
        assert all(pair["p_holm"] >= 0.05
                   for key, table in results["registered"].items() if key.startswith(f"{split}/")
                   for pair in table["comparisons"])
    for lab in ("DU17", "HAN17", "KLINGBEIL24", "SCHEMATIC25"):
        assert {row["model"] for row in results["restricted_labs"][lab]["scores"]} == set(results["model_status"])

    overall = results["overall"]
    assert overall["tracks"] == ["test", "fresh"]
    assert overall["budgets"] == [5, 10, 20, 50]
    assert not overall["unranked"]
    assert {row["model"] for row in overall["scores"]} == set(results["model_status"])
    for row in overall["scores"]:
        cells = [next(score["ratio"] for score in results["registered"][f"{track}/{k}"]["scores"]
                      if score["model"] == row["model"] and score["variant"] == "k-shot")
                 for track in overall["tracks"] for k in overall["budgets"]]
        assert math.isclose(row["score"], 100 / math.prod(cells) ** (1 / 8))

    frontier = results["post_hoc_frontier"]
    post = {"ParalogMap-RF", "TL-iGeneCombo", "GAIN-MLP", "AE-MultiFM-Ridge", "scLAMBDA-fitness", "TxPert-KG",
            "PiLSL-GNN"}
    assert set(frontier["models"]) == post and post.isdisjoint(results["model_status"])
    registered_scores = {row["model"]: row for row in overall["scores"]}
    joint = {row["model"]: row for row in frontier["overall"]["scores"]}
    assert set(joint) == set(registered_scores) | post and not frontier["overall"]["unranked"]
    for name, row in registered_scores.items():
        # Post-hoc entries may move a registered method's rank but never its score.
        assert joint[name]["score"] == pytest.approx(row["score"], rel=1e-12)
        assert joint[name]["registered_rank"] == row["rank"] and not joint[name]["post_hoc"]
    assert all(joint[name]["post_hoc"] and joint[name]["registered_rank"] is None for name in post)
    ranks = {}
    for row in frontier["overall"]["scores"]:
        assert row["rank"] == ranks.setdefault(f"{row['score']:.3f}", row["rank"])
    board = (tmp_path / "LEADERBOARD.md").read_text(encoding="utf-8")
    assert "**It is not preregistered.**" in board
    assert all(f"| {name} \u2020 |" in board for name in post)
    for pair in frontier["holm_significant_pairs"]:
        assert any(name in pair[1] + pair[2] for name in post)
    assert "unverified" in board and "unhashed copy" in board
    assert set(frontier["joint_comparisons"]) == set(results["registered"])
    for key, pairs in frontier["joint_comparisons"].items():
        variant = "frozen" if key.endswith("/0") else "k-shot"
        names = post | {row["model"] for row in results["registered"][key]["scores"] if row["variant"] == variant}
        expected_pairs = {frozenset(pair) for pair in combinations(names, 2)}
        assert {frozenset((pair["a"], pair["b"])) for pair in pairs} == expected_pairs
        assert len(pairs) == len(expected_pairs)
        assert all(pair["a_variant"] == pair["b_variant"] == variant for pair in pairs)
        assert all(0 <= pair["p_holm"] <= 1 for pair in pairs)

    if correction := results.get("burgold_correction"):
        cellgemma = correction.get("cellgemma")
        if cellgemma and cellgemma.get("route_b_status"):
            assert set(cellgemma["development"]) == {"CellGemma-A-token", "CellGemma-A-prompt"}
            winner = cellgemma["registered"]
            assert set(cellgemma["route_scores"]) == {winner}
            assert set(cellgemma["route_scores"][winner]) == set(results["registered"])
            assert {name for name in results["model_status"] if name.startswith("CellGemma-")} == {winner}
            if winner == "CellGemma-A-token":
                label = "CellGemma-A-token (embedding baseline)"
                assert cellgemma["display_name"] == label
                assert f"| {label} |" in (tmp_path / "LEADERBOARD.md").read_text(encoding="utf-8")
            for receipt in cellgemma["holdout_receipts"].values():
                assert receipt["attempt"]["methods"] == {winner: cellgemma["development"][winner]["winner"]}
                assert receipt["complete"]["completed"] == [winner]
        assert "FS_LIN5_lam" not in {row["model"] for row in correction["zero_shot"]}
        assert set(correction["adapted_tables"]) == {
            f"{track}/{k}" for track in ("dev", "test", "fresh") for k in overall["budgets"]
        }
        for key, table in correction["adapted_tables"].items():
            track, k = key.split("/")
            assert len(table["scores"]) == len(results["model_status"])
            for row in table["scores"]:
                name = row["model"].removesuffix(" + k-shot")
                assert row["model"].endswith(" + k-shot") or name == "FS_LIN5_lam"
                if track in overall["tracks"]:
                    method = next(method for method in overall["scores"] if method["model"] == name)
                    assert row["ratio"] == method["ratios_by_budget"][track][k]
        assert set(correction["footprints"]) == {
            f"{track}/{method}" for method in results["model_status"] for track in ("dev", "test", "fresh")
        }
        for tables in correction["breakdowns"].values():
            for table in tables:
                ranks = {}
                for row in table["scores"]:
                    assert row["rank"] == ranks.setdefault(f"{row['ratio']:.3f}", row["rank"])
                    assert row["model"].endswith(" + k-shot") or row["model"] == "FS_LIN5_lam" or table["k"] == 0
                assert all(0 <= comparison["p_holm"] <= 1 for comparison in table["comparisons"])


@pytest.mark.parametrize("cohort", ("pilot", "registered"))
def test_report_rejects_frontier_receipt_in_registered_roster(tmp_path, capsys, cohort):
    from tools import external_report

    pilot = tmp_path / "pilot"
    registered = tmp_path / "registered"
    runs = tmp_path / cohort
    runs.mkdir()
    stem = runs / "dev.GAIN-MLP.report.0"
    rows = [{"model": "GAIN-MLP", "split": "dev", "k": 0, "mse": 1.0, "frozen_mse": 1.0}]
    Path(f"{stem}.json").write_text(json.dumps({"rows": rows}), encoding="utf-8")
    Path(f"{stem}.inputs.json").write_text(json.dumps({"files": {"bench_pairs.csv.gz": "cohort"},
                                                     "protocol": "protocol"}), encoding="utf-8")
    with pytest.raises(SystemExit, match="2"):
        external_report.main(["--runs", str(pilot), "--registered-runs", str(registered),
                              "--out", str(tmp_path / "board.md"), "--json", str(tmp_path / "results.json")])
    assert "outside the registered roster: GAIN-MLP" in capsys.readouterr().err
    assert not (tmp_path / "board.md").exists()


def test_failed_replay_preserves_existing_outputs(tmp_path, monkeypatch):
    from tools import reproduce_external_report as replay

    board = tmp_path / "LEADERBOARD.md"
    results = tmp_path / "external-results.json"
    board.write_bytes(b"previous board")
    results.write_bytes(b"previous results")

    def reject_frontier(*_):
        raise ValueError("Frontier receipts do not match their registration")

    monkeypatch.setattr(replay.external_report, "attach_frontier", reject_frontier)
    with pytest.raises(ValueError, match="do not match their registration"):
        replay.main(["--output", str(tmp_path)])
    assert board.read_bytes() == b"previous board"
    assert results.read_bytes() == b"previous results"


def test_frontier_receipts_must_match_their_registration(tmp_path):
    from zipfile import ZipFile

    import pandas as pd
    from tools.external_report import attach_frontier, frontier_registration

    root = Path(__file__).resolve().parents[1]
    protocol = frontier_registration()["protocol"]
    with ZipFile(root / "leaderboard" / "external-receipts.zip") as archive:
        for name in protocol["files_sha256"]:
            (tmp_path / name).write_bytes(archive.read(f"frontier/{name}"))
        assert {entry.filename.removeprefix("frontier/") for entry in archive.infolist()
                if entry.filename.startswith("frontier/")} == set(protocol["files_sha256"])
    assert "scELMo-ridge" in protocol["excluded"] and "State-SE-ridge" in protocol["excluded"]
    assert protocol["status"].startswith("Post-hoc") and "Not preregistered" in protocol["status"]
    victim = tmp_path / "dev.GAIN-MLP.select.0.json"
    victim.write_bytes(victim.read_bytes() + b" ")
    with pytest.raises(ValueError, match="do not match their registration"):
        attach_frontier(tmp_path, pd.DataFrame())
