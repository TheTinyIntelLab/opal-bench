"""Regenerate the published comparison from the files in the checkout."""

import json
import math
import subprocess
import sys
from pathlib import Path


def test_reproduce_external_leaderboard(tmp_path):
    root = Path(__file__).resolve().parents[1]
    subprocess.run([sys.executable, "-m", "tools.reproduce_external_report", "--output", str(tmp_path)],
                   cwd=root, check=True)
    for name in ("LEADERBOARD.md", "external-results.json"):
        expected = (root / "leaderboard" / name).read_text(encoding="utf-8")
        assert (tmp_path / name).read_text(encoding="utf-8") == expected, name

    results = json.loads((tmp_path / "external-results.json").read_text(encoding="utf-8"))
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
