# SPDX-License-Identifier: GPL-3.0-only

from datetime import datetime, timedelta
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import pytest

from tracks import build_combined_leaderboard as combined


ROOT = Path(__file__).resolve().parents[1]
TRACKS = ROOT / "tracks"
GROWTH_BLIND = TRACKS / "growth-blind"


def read_json(path):
    return json.loads(path.read_bytes())


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_combined_spec_hash_and_timestamp():
    receipt = read_json(TRACKS / "COMBINED_SCORE_SPEC.sha256.json")
    assert receipt["file"] == "COMBINED_SCORE_SPEC.md"
    assert receipt["sha256"] == sha256(TRACKS / receipt["file"])
    assert receipt["timezone"] == "Asia/Kolkata"
    assert datetime.fromisoformat(receipt["timestamp_ist"]).utcoffset() == timedelta(hours=5, minutes=30)


def test_growth_blind_prereg_disjointness_and_receipts(tmp_path):
    prereg = read_json(GROWTH_BLIND / "PREREGISTRATION.sha256.json")
    assert prereg["timezone"] == "Asia/Kolkata"
    assert datetime.fromisoformat(prereg["timestamp_ist"]).utcoffset() == timedelta(hours=5, minutes=30)
    for fname in ("PREREGISTRATION.md", "splits.json", "DATA_LICENSES.md"):
        assert sha256(GROWTH_BLIND / fname) == prereg["files"][fname]
    assert sha256(ROOT / "data/redistributable/bench_pairs.csv.gz") == prereg["files"]["bench_pairs.csv.gz"]

    splits = read_json(GROWTH_BLIND / "splits.json")
    assert splits["disjointness_verified"] == {
        "lab_overlap": 0,
        "gene_overlap": 0,
        "pair_key_overlap": 0,
        "spent_or_restricted_overlap": 0,
    }

    subprocess.run(
        [sys.executable, str(GROWTH_BLIND / "build_leaderboard.py"), "--check"],
        cwd=tmp_path,
        check=True,
    )
    board = read_json(GROWTH_BLIND / "leaderboard.json")
    ledger = {e["name"]: e for e in read_json(GROWTH_BLIND / "SPENT_HOLDOUT_LEDGER.json")}
    assert len(board["sealed"]) == 10
    assert board["sealed"][0]["name"] == "OPAL_V2_GROWTH"
    for row in board["sealed"]:
        rec_path = GROWTH_BLIND / "receipts" / f"{row['name']}_sealed.json"
        assert sha256(rec_path) == ledger[row["name"]]["receipt_sha256"]


def test_eligible_combined_scores_recompute_from_track_leaderboards():
    board = read_json(TRACKS / "combined_leaderboard.json")
    growth = read_json(GROWTH_BLIND / "leaderboard.json")["sealed"]
    norman = read_json(TRACKS / "norman-expression/leaderboard.json")["holdout"]
    emeraldbay = read_json(TRACKS / "emeraldbay-chem/leaderboard.json")["sealed"]
    growth_scores = {row["name"]: row["growth_blind_score"] for row in growth}
    norman_scores = {row["name"]: row["holdout_fewshot"]["norman_score"] for row in norman}
    emeraldbay_scores = {row["entrant"]: row["sealed_score"] for row in emeraldbay}
    expected_ids = {
        "Opal v2": ("OPAL_V2_GROWTH", "OPAL_V2_NORMAN", "OPAL_V2_EMERALDBAY"),
        "Singles-ridge": ("SINGLES_RIDGE", "SINGLES_RIDGE", "SINGLES_RIDGE"),
        "Opal v1": ("OPAL_V1_GROWTH", "OPAL_V1_KERNEL", "OPAL_V1_EMERALDBAY"),
        "MID": ("MID", "MID", "MID"),
        "MAX_ABS": ("MAX_ABS", "MAX_ABS", "MAX_ABS"),
        "ADD": ("ADD", "ADD", "ADD"),
        "ZERO": ("ZERO", "ZERO", "ZERO"),
    }
    assert {row["model"] for row in board["eligible"]} == {"Opal v2", "Opal v1", "Singles-ridge"}
    assert {row["model"] for row in board["unqualified"]} == {"MID", "MAX_ABS", "ADD", "ZERO"}
    for row in board["unqualified"]:
        growth_id, norman_id, emeraldbay_id = expected_ids[row["model"]]
        assert tuple(row["entrant_ids"].values()) == expected_ids[row["model"]]
        g, n, e = growth_scores[growth_id], norman_scores[norman_id], emeraldbay_scores[emeraldbay_id]
        assert tuple(row["track_scores"].values()) == (g, n, e)
        assert row["comparison_score"] == (g * n * e) ** (1 / 3)
        assert row["combined_score"] is None and row["rank"] is None
        assert row["qualification_status"] == "below_emeraldbay_floor"
    assert board["eligible"][0]["model"] == "Opal v2"
    for rank, row in enumerate(board["eligible"], start=1):
        growth_id, norman_id, emeraldbay_id = expected_ids[row["model"]]
        assert tuple(row["entrant_ids"].values()) == expected_ids[row["model"]]
        g, n, e = growth_scores[growth_id], norman_scores[norman_id], emeraldbay_scores[emeraldbay_id]
        assert tuple(row["track_scores"].values()) == (g, n, e)
        assert row["combined_score"] == (g * n * e) ** (1 / 3)
        assert row["rank"] == rank
        assert row["growth_protocol"] == "sealed_blind"
    assert board["eligible"] == sorted(board["eligible"], key=lambda row: (-row["combined_score"], row["model"]))

    [historical] = board["historical"]
    provenance = read_json(TRACKS / "historical_growth_provenance.json")
    results = json.loads(subprocess.check_output(
        ["git", "show", f"{provenance['commit']}:{provenance['results']['path']}"], cwd=ROOT
    ))
    g = next(row["score"] for row in results["post_hoc_frontier"]["overall"]["scores"] if row["model"] == "Opal-v2")
    n, e = norman_scores["OPAL_V2_NORMAN"], emeraldbay_scores["OPAL_V2_EMERALDBAY"]
    assert historical["model"] == "Opal v2 (historical post-hoc growth)"
    assert tuple(historical["track_scores"].values()) == (g, n, e)
    assert historical["historical_combined_score"] == (g * n * e) ** (1 / 3)
    assert historical["growth_protocol"] == "historical_post_hoc"
    assert historical["combined_score"] is None
    assert historical["rank"] is None


@pytest.mark.parametrize(("norman_score", "score_all", "expected"), [
    (100.0, 100.0, "eligible"),
    (99.9999, 100.0, "unqualified"),
    (100.0, 99.9999, "unqualified"),
])
def test_combined_norman_floor(monkeypatch, norman_score, score_all, expected):
    def with_candidate(path):
        board = read_json(path)
        track = path.parent.name
        if track == "growth-blind":
            board["sealed"].append({
                "name": "candidate", "growth_blind_score": 110.0, "zeroshot_k0_ratio": 1.0,
            })
        elif track == "norman-expression":
            board["holdout"].append({
                "name": "candidate", "holdout_fewshot": {
                    "norman_score": norman_score, "score_all": score_all, "score_de20": 100.0,
                },
            })
        elif track == "emeraldbay-chem":
            board["sealed"].append({
                "entrant": "candidate", "sealed_score": 210.0, "qualification_status": "qualified",
            })
        return board

    monkeypatch.setattr(combined, "read_json", with_candidate)
    assert any(row["model"] == "candidate" for row in combined.build_leaderboard()[expected])


def test_ineligible_models_render_a_dash():
    board = read_json(TRACKS / "combined_leaderboard.json")
    markdown = (TRACKS / "combined_leaderboard.md").read_text(encoding="utf-8")
    cells = [line.split(" | ") for line in markdown.splitlines() if line.startswith("| — |")]
    rows = {columns[1]: columns for columns in cells}
    assert board["ineligible"]
    for model in board["ineligible"]:
        assert None in model["track_scores"].values()
        assert model["combined_score"] is None
        assert model["rank"] is None
        assert rows[model["model"]][5] == "—"
    assert rows["Opal v2 (historical post-hoc growth)"][5] == "—"


def test_combined_outputs_are_current(tmp_path):
    subprocess.run(
        [sys.executable, str(TRACKS / "build_combined_leaderboard.py"), "--check"],
        cwd=tmp_path,
        check=True,
    )
    markdown = (TRACKS / "combined_leaderboard.md").read_text(encoding="utf-8")
    summary = markdown.split("\n\n", 2)[2].split("\n\n## Entrants", 1)[0]
    for readme in (ROOT / "README.md", TRACKS / "README.md"):
        assert summary in readme.read_text(encoding="utf-8")


def test_superseded_emeraldbay_number_is_absent():
    superseded = b"%d.%02d" % divmod(46045, 100)
    paths = [
        *TRACKS.glob("COMBINED_SCORE_SPEC*"),
        *TRACKS.glob("*combined_leaderboard*"),
        TRACKS / "historical_growth_provenance.json",
        TRACKS / "README.md",
        ROOT / "README.md",
        ROOT / "SHA256SUMS.txt",
        Path(__file__),
    ]
    for path in paths:
        assert superseded not in path.read_bytes(), path
