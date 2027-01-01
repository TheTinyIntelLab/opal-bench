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
GROWTH = TRACKS / "growth"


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


def test_growth_prereg_disjointness_and_receipts(tmp_path):
    prereg = read_json(GROWTH / "PREREGISTRATION.sha256.json")
    assert prereg["timezone"] == "Asia/Kolkata"
    assert datetime.fromisoformat(prereg["timestamp_ist"]).utcoffset() == timedelta(hours=5, minutes=30)
    for fname in ("PREREGISTRATION.md", "splits.json", "DATA_LICENSES.md"):
        assert sha256(GROWTH / fname) == prereg["files"][fname]
    assert sha256(ROOT / "data/redistributable/bench_pairs.csv.gz") == prereg["files"]["bench_pairs.csv.gz"]

    splits = read_json(GROWTH / "splits.json")
    assert splits["disjointness_verified"] == {
        "lab_overlap": 0,
        "gene_overlap": 0,
        "pair_key_overlap": 0,
        "spent_or_restricted_overlap": 0,
    }

    subprocess.run(
        [sys.executable, str(GROWTH / "build_leaderboard.py"), "--check"],
        cwd=tmp_path,
        check=True,
    )
    board = read_json(GROWTH / "leaderboard.json")
    ledger = {e["name"]: e for e in read_json(GROWTH / "SPENT_HOLDOUT_LEDGER.json")}
    assert len(board["sealed"]) == 17
    assert "OPAL_V1_GROWTH" in {row["name"] for row in board["sealed"]}
    for row in board["sealed"]:
        rec_path = GROWTH / "receipts" / f"{row['name']}_sealed.json"
        assert sha256(rec_path) == ledger[row["name"]]["receipt_sha256"]


def test_eligible_combined_scores_recompute_from_track_leaderboards():
    board = read_json(TRACKS / "combined_leaderboard.json")
    growth = read_json(GROWTH / "leaderboard.json")["sealed"]
    norman = read_json(TRACKS / "norman-expression/leaderboard.json")["holdout"]
    emeraldbay = read_json(TRACKS / "emeraldbay-chem/leaderboard.json")["sealed"]
    growth_scores = {row["name"]: row["growth_blind_score"] for row in growth}
    norman_scores = {row["name"]: row["holdout_fewshot"]["norman_score"] for row in norman}
    emeraldbay_scores = {row["entrant"]: row["sealed_score"] for row in emeraldbay}

    assert len(board["combined"]) == 17
    assert {row["model"] for row in board["ineligible"]} == {"CHEMCPA_STYLE", "DEEPCE_MULTIDCP_STYLE"}
    for row in board["ineligible"]:
        assert row["ineligibility_reason"] and "RDKit" in row["ineligibility_reason"]

    # Existing published combined scores must remain unchanged
    by_model = {row["model"]: row for row in board["combined"]}
    assert round(by_model["Singles-ridge"]["combined_score"], 3) == 153.511
    assert round(by_model["Opal v1"]["combined_score"], 3) == 150.949
    assert round(by_model["MID"]["combined_score"], 3) == 122.211
    assert round(by_model["MAX_ABS"]["combined_score"], 3) == 110.861
    assert round(by_model["ADD"]["combined_score"], 3) == 109.894
    assert round(by_model["ZERO"]["combined_score"], 3) == 32.014

    assert board["combined"][0]["model"] == "Singles-ridge"
    for rank, row in enumerate(board["combined"], start=1):
        g_id, n_id, e_id = row["entrant_ids"]["growth"], row["entrant_ids"]["norman-expression"], row["entrant_ids"]["emeraldbay-chem"]
        g, n, e = growth_scores[g_id], norman_scores[n_id], emeraldbay_scores[e_id]
        assert tuple(row["track_scores"].values()) == (g, n, e)
        assert row["combined_score"] == (g * n * e) ** (1 / 3)
        assert row["rank"] == rank
        assert row["growth_protocol"] == "sealed_blind"
    assert board["combined"] == sorted(board["combined"], key=lambda row: (-row["combined_score"], row["model"]))
    assert "historical" not in board


@pytest.mark.parametrize(("norman_score", "score_all", "expected"), [
    (100.0, 100.0, "eligible"),
    (99.9999, 100.0, "unqualified"),
    (100.0, 99.9999, "unqualified"),
])
def test_combined_norman_floor(monkeypatch, norman_score, score_all, expected):
    def with_candidate(path):
        board = read_json(path)
        track = path.parent.name
        if track == "growth":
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
        TRACKS / "README.md",
        ROOT / "README.md",
        ROOT / "SHA256SUMS.txt",
        Path(__file__),
    ]
    for path in paths:
        assert superseded not in path.read_bytes(), path
