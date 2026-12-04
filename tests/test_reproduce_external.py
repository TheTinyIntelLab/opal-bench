"""Regenerate the published comparison from the files in the checkout."""

import json
import math
import subprocess
import sys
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
