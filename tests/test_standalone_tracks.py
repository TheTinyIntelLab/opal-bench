# SPDX-License-Identifier: GPL-3.0-only
import hashlib
import json
import runpy
import shutil
import subprocess
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
TRACKS = ROOT / "tracks"
NORMAN = TRACKS / "norman-expression"
EMERALDBAY = TRACKS / "emeraldbay-chem"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


@pytest.mark.parametrize("track", [NORMAN, EMERALDBAY], ids=lambda track: track.name)
def test_frozen_handoff_file_hashes(track):
    for name, record in read_json(track / "PROVENANCE.json")["files"].items():
        path = track / name
        assert path.is_file(), name
        if "path_edit" not in record:
            assert sha256(path) == record["handoff_sha256"], name


def test_norman_leaderboard_and_ledger_match_frozen_receipts():
    hashes = read_json(NORMAN / "PREREGISTRATION.sha256.json")["files"]
    for name in ("PREREGISTRATION.md", "splits.json", "DATA_LICENSES.md"):
        assert sha256(NORMAN / name) == hashes[name]

    leaderboard = read_json(NORMAN / "leaderboard.json")
    ledger = {entry["name"]: entry for entry in read_json(NORMAN / "SPENT_HOLDOUT_LEDGER.json")}
    expected = set()
    for mode in ("dev", "holdout"):
        rows = leaderboard[mode]
        assert len(rows) == 12
        for row in rows:
            name = row["name"]
            receipt = NORMAN / "receipts" / f"{name}_{mode}.json"
            expected.add(receipt.name)
            data = read_json(receipt)
            assert data["track"] == "norman-expression"
            assert data["mode"] == mode
            assert data["splits_sha256"] == hashes["splits.json"]
            assert data["data_sha256"] == hashes["norman_log2.npz"]
            score = data[f"{mode}_fewshot"]["norman_score"]
            assert score == row[f"{mode}_fewshot"]["norman_score"]
            if mode == "holdout":
                assert sha256(receipt) == ledger[name]["receipt_sha256"]
                assert score == ledger[name]["norman_score"]
    assert len(expected) == 24
    assert {p.name for p in (NORMAN / "receipts").glob("*.json")} == expected
    assert leaderboard["holdout"][0]["name"] == "OPAL_V2_NORMAN"


def test_emeraldbay_floor_uses_unrounded_zero_and_positive_correlation(tmp_path, monkeypatch):
    load_rows = runpy.run_path(str(EMERALDBAY / "build_leaderboard.py"))["load_rows"]
    monkeypatch.setitem(load_rows.__globals__, "RECEIPT_DIR", tmp_path)
    for entrant in ("ZERO", "SINGLES_RIDGE"):
        for split in ("dev", "sealed"):
            shutil.copyfile(EMERALDBAY / "receipts" / f"{entrant}__{split}.json",
                            tmp_path / f"{entrant}__{split}.json")
    path = tmp_path / "SINGLES_RIDGE__sealed.json"
    candidate = read_json(path)
    zero = read_json(tmp_path / "ZERO__sealed.json")["emeraldbay_chem_score"]
    candidate["emeraldbay_chem_score"] = zero + 1e-7
    for correlation, expected in [(0.0, "below_emeraldbay_floor"), (1e-7, "qualified")]:
        candidate["track_A_unseen_context"]["k=0"]["pearson_delta"] = correlation
        path.write_text(json.dumps(candidate), encoding="utf-8")
        assert load_rows()[0]["qualification_status"] == expected


def test_emeraldbay_leaderboard_and_ledger_match_frozen_receipts(tmp_path):
    subprocess.run(
        [sys.executable, str(EMERALDBAY / "build_leaderboard.py"), "--check"],
        cwd=tmp_path,
        check=True,
    )

    ledger = read_json(EMERALDBAY / "records" / "SPENT_HOLDOUT_LEDGER.json")
    prereg_hash = sha256(EMERALDBAY / "PREREGISTRATION_BENCH.json")
    assert prereg_hash == (EMERALDBAY / "PREREGISTRATION_BENCH.sha256").read_text().split()[0]
    assert ledger["bench_preregistration_sha256"] == prereg_hash
    split_hash = sha256(EMERALDBAY / "data" / "splits_locked.json")
    assert ledger["splits_sha256"] == split_hash

    rows = read_json(EMERALDBAY / "leaderboard.json")["sealed"]
    assert len(rows) == 13
    names = set()
    zero = next(row["sealed_score"] for row in rows if row["entrant"] == "ZERO")
    assert {row["entrant"] for row in rows if row["qualification_status"] == "below_emeraldbay_floor"} == {
        "ADD", "BLISS_EXPR", "MAX_ABS", "MID", "ZERO",
    }
    for row in rows:
        assert (row["qualification_status"] == "qualified") == (
            row["sealed_score"] > zero and row["track_A_k0_pearson_delta"] > 0
        )
        for mode in ("dev", "sealed"):
            path = EMERALDBAY / row[f"{mode}_receipt"]
            names.add(path.name)
            receipt = read_json(path)
            assert receipt["entrant"] == row["entrant"]
            assert receipt["split"] == mode
            assert receipt["receipt_hashes"]["splits_sha256"] == split_hash
            assert receipt["receipt_hashes"]["prereg_sha256"] == prereg_hash
    assert len(names) == 26
    assert {p.name for p in (EMERALDBAY / "receipts").glob("*.json")} == names

    winner = rows[0]
    final = ledger["sealed_evaluations"][-1]
    assert winner["entrant"] == final["entrant"] == "OPAL_V2_EMERALDBAY"
    assert winner["sealed_receipt_sha256"] == final["receipt_sha256"]
    assert winner["sealed_score"] == final["emeraldbay_chem_score"]
    scores = {row["entrant"]: round(row["sealed_score"], 2) for row in rows}
    assert [scores[name] for name in ("OPAL_V2_EMERALDBAY", "ZERO", "CPA_STYLE")] == [
        458.64, 208.31, 361.88,
    ]
