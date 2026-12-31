# SPDX-License-Identifier: GPL-3.0-only
import hashlib
import json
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
    for row in rows:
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
