# SPDX-License-Identifier: GPL-3.0-only
"""Render the public ledger using only recorded attempts and frozen results."""

import argparse
import hashlib
import io
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tracks.governance import (
    ROOT, STATUSES, TRACKS, V21_REPLAYS, check_or_write, published_score, read_json, receipt_paths,
    require, sha256, verified_replay_score,
)

ARCHIVE = "leaderboard/external-receipts.zip"
RESULTS = "leaderboard/external-results.json"
SUPPLEMENTAL = "leaderboard/supplemental-results.json"
LEGACY_SHA256 = {
    ARCHIVE: "391cdcb4311a56341b5694051ded0a2ee694e406d7ef715974611998bec82d76",
    RESULTS: "c7ae5d554fc896bbd6abcda21e29ae62be9e780ce4f4ade0398175d47d52cab8",
    SUPPLEMENTAL: "83dc5a1f78e90cd1e33e045c3a83d642aab99a6e437663dd93765f3fa9648b0e",
}
REPORT = re.compile(r"(registered|frontier)/(test|fresh)\.(.+)\.report\.\d+\.json")
# The growth entry keeps the pre-rename receipt field name. See tracks/TRACK_RENAME.md.
SCORE_FIELDS = {
    "growth": "growth_blind_score",
    "norman-expression": "norman_score",
    "emeraldbay-chem": "emeraldbay_chem_score",
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def event(entrant, phase, path, sha, *, timestamp=None, evaluator=None, score=None, metric=None,
          status="completed", selector=None):
    return {
        "entrant": entrant, "phase": phase, "status": status, "timestamp_ist": timestamp,
        "evaluator_attribution": evaluator, "receipt_path": path, "receipt_sha256": sha,
        "source_selector": selector, "score": score, "score_metric": metric,
    }


def legacy_events(root):
    for name, expected in LEGACY_SHA256.items():
        require(sha256(root / name) == expected, f"Frozen growth-legacy SHA-256 mismatch: {name}")

    results = read_json(root / RESULTS)
    correction = results["burgold_correction"]
    rows = []
    with zipfile.ZipFile(root / ARCHIVE) as archive:
        amendments = sorted(n for n in archive.namelist() if n.startswith("protocol/") and n.endswith(".sha256.json"))
        require(len(amendments) == 11, "Legacy archive lost a preregistration amendment")
        for name in amendments:
            lock = json.loads(archive.read(name))
            require(digest(archive.read(f"protocol/{lock['file']}")) == lock["sha256"],
                    f"Legacy preregistration amendment mismatch: {name}")
        protocol = read_json(root / "PREREG_EXTERNAL.sha256.json")
        require(sha256(root / protocol["file"]) == protocol["sha256"], "Legacy preregistration mismatch")
        for member in sorted(archive.namelist()):
            match = REPORT.fullmatch(member)
            if match is None:
                continue
            group, split, name = match.groups()
            if group == "registered":
                summary = results["registered"][f"{split}/0"]["scores"]
                ratio = next((r["ratio"] for r in summary if r["model"] == name), None)
                attempt = results["locked_attempts"][split]["attempt"]
                timestamp, evaluator = attempt["timestamp_ist"], attempt["review_mode"]
                inputs = json.loads(archive.read(member.replace(".json", ".inputs.json")))
                require(inputs["protocol"] == protocol["sha256"], f"Legacy receipt protocol mismatch: {member}")
            else:
                ratio = results["post_hoc_frontier"]["scores"][name][f"{split}/0"]["ratio"]
                timestamp, evaluator = None, "Post-hoc frontier round"
            rows.append(event(name, f"{group}/{split}", f"{ARCHIVE}::{member}", digest(archive.read(member)),
                              timestamp=timestamp, evaluator=evaluator, score=ratio, metric="k=0 MSE/MID"))

        replay_member = "burgold/replay.json"
        replay = archive.read(replay_member)
        replay_hash = digest(replay)
        for selector, attempt in sorted(correction["attempts"].items()):
            split, name = selector.split("/", 1)
            if split == "dev":
                continue
            summary = next((r for r in correction["zero_shot"] if r["model"] == name), {})
            ratio = summary.get("locked_test" if split == "test" else "shen26")
            rows.append(event(name, f"Burgold correction/{split}", f"{ARCHIVE}::{replay_member}", replay_hash,
                              timestamp=attempt["timestamp_ist"], evaluator="Burgold correction replay",
                              score=ratio, metric="k=0 MSE/MID", selector=f"attempts/{selector}"))

        for member, record in sorted(correction["retries"].items()):
            match = re.fullmatch(r"(test|fresh)\.(.+)\.report\.\d+\.retry\.\d+\.json", member)
            if match:
                split, name = match.groups()
                rows.append(event(name, f"Burgold correction/{split}", f"{ARCHIVE}::{replay_member}", replay_hash,
                                  timestamp=record["attempt"]["timestamp_ist"], evaluator="Burgold correction replay",
                                  status="failed" if "failure" in record else "completed", selector=f"retries/{member}"))

    cellgemma = correction["cellgemma"]
    name = cellgemma["registered"]
    for split, receipt in sorted(cellgemma["holdout_receipts"].items()):
        rows.append(event(name, f"CellGemma/{split}", RESULTS, LEGACY_SHA256[RESULTS],
                          timestamp=receipt["attempt"]["timestamp_ist"], evaluator="Registered Route A",
                          score=cellgemma["route_scores"][name][f"{split}/0"]["ratio"], metric="k=0 MSE/MID",
                          selector=f"burgold_correction/cellgemma/holdout_receipts/{split}"))

    supplemental = read_json(root / SUPPLEMENTAL)
    for group in ("completed", "failed", "previous_attempts"):
        for index, receipt in enumerate(supplemental[group]):
            scores = {row["unit"]: row["ratio"] for row in receipt.get("scores", {}).get("abbvie", [])
                      if row["k"] == 0 and row["variant"] == "frozen"}
            rows.append(event(receipt["model"], "Restricted supplemental", SUPPLEMENTAL, LEGACY_SHA256[SUPPLEMENTAL],
                              timestamp=receipt["attempt"]["timestamp_ist"], evaluator="Supplemental growth round",
                              score=scores or None, metric="k=0 MSE/MID by unit",
                              selector=f"{group}/{index}", status="completed" if group == "completed" else "failed"))

    provenance = read_json(root / "tracks/historical_growth_provenance.json")
    commit = provenance["commit"]
    has_commit = subprocess.run(["git", "cat-file", "-e", f"{commit}^{{commit}}"], cwd=root, capture_output=True).returncode == 0
    if has_commit:
        blobs = {}
        for source in (provenance["receipt_archive"], provenance["results"]):
            ref = f"{commit}:{source['path']}"
            blob = subprocess.check_output(["git", "rev-parse", "--verify", ref], cwd=root, text=True).strip()
            data = subprocess.check_output(["git", "cat-file", "blob", blob], cwd=root)
            require(blob == source["git_blob"] and digest(data) == source["sha256"],
                    f"Historical growth artifact hash mismatch: {ref}")
            blobs[source["path"]] = data
        historical = json.loads(blobs[RESULTS])["post_hoc_frontier"]["overall"]["scores"]
        name = provenance["entrant"]
        overall = next(row["score"] for row in historical if row["model"] == name and row["post_hoc"])
        with zipfile.ZipFile(io.BytesIO(blobs[ARCHIVE])) as archive:
            for member, expected in provenance["receipt_archive"]["reports"].items():
                require(digest(archive.read(member)) == expected, f"Historical growth receipt mismatch: {member}")
                split = member.split("/")[1].split(".")[0]
                if split != "dev":
                    row = event("Opal v2", f"Historical post-hoc/{split}", f"{commit}:{ARCHIVE}::{member}", expected,
                                evaluator="Historical post-hoc frontier round")
                    row["published_overall_score"] = overall
                    rows.append(row)
    else:
        overall = provenance["published_overall_score"]
        for member, expected in provenance["receipt_archive"]["reports"].items():
            split = member.split("/")[1].split(".")[0]
            if split != "dev":
                row = event("Opal v2", f"Historical post-hoc/{split}", f"{commit}:{ARCHIVE}::{member}", expected,
                            evaluator="Historical post-hoc frontier round (provenance manifest fallback)")
                row["published_overall_score"] = overall
                rows.append(row)
    return rows


def standalone_events(root, track):
    directory = root / "tracks" / track
    ledger_path = directory / ("records/SPENT_HOLDOUT_LEDGER.json" if track == "emeraldbay-chem"
                               else "SPENT_HOLDOUT_LEDGER.json")
    ledger = read_json(ledger_path)
    if track == "emeraldbay-chem":
        ledger = ledger["sealed_evaluations"]
    attribution = f"{track} frozen benchmark handoff"
    linked = set()
    rows = []
    for entry in ledger:
        name = entry.get("name", entry.get("entrant"))
        path = directory / "receipts" / Path(entry.get("receipt_file", entry.get("receipt_path"))).name
        match = path.is_file() and sha256(path) == entry["receipt_sha256"]
        if match:
            linked.add(path)
        rows.append(event(name, "sealed", path.relative_to(root).as_posix() if match else None,
                          entry["receipt_sha256"], timestamp=entry["timestamp_ist"], evaluator=attribution,
                          score=entry[SCORE_FIELDS[track]], metric=SCORE_FIELDS[track],
                          status="completed" if match else "superseded-receipt-unavailable",
                          selector=ledger_path.relative_to(root).as_posix()))
    for path in receipt_paths(root, track):
        if path not in linked:
            receipt = read_json(path)
            # EmeraldBay baseline evaluations live in the receipt directory, outside its promotion ledger.
            if not any(row["entrant"] == receipt.get("entrant", receipt.get("name")) for row in rows):
                rows.append(event(receipt.get("entrant", receipt.get("name")), "sealed",
                                  path.relative_to(root).as_posix(), sha256(path),
                                  timestamp=receipt.get("timestamp_ist"), evaluator=attribution,
                                  score=published_score(track, receipt),
                                  metric=SCORE_FIELDS[track]))
    if track == "emeraldbay-chem":
        # RESEARCH_RECORD.md documents that all 12 baselines were originally scored before the SHA-256 seeding fix
        # and then rescored, overwriting the original receipt files. Record those 12 historical attempts explicitly.
        pre_fix_baselines = sorted(
            read_json(p)["entrant"] for p in receipt_paths(root, track) if p not in linked
        )
        for bname in pre_fix_baselines:
            rows.append(event(
                bname, "sealed-pre-seeding-fix", None, None,
                timestamp=None,
                evaluator="emeraldbay-chem pre-seeding-fix run (documented in RESEARCH_RECORD.md; receipt overwritten)",
                score=None, metric=SCORE_FIELDS[track],
                status="superseded-receipt-unavailable",
                selector="tracks/emeraldbay-chem/records/RESEARCH_RECORD.md",
            ))
    return rows


def build(root=ROOT):
    replay_path = root / V21_REPLAYS
    replay_digest = sha256(replay_path)
    evidence = read_json(replay_path)
    combined = read_json(root / "tracks/combined_leaderboard.json")
    emerald = read_json(root / "tracks/emeraldbay-chem/leaderboard.json")
    tracks = {}
    for track, status in STATUSES.items():
        rows = legacy_events(root) if track == "growth-legacy" else standalone_events(root, track)
        for index, replay in enumerate(evidence["replays"]):
            if replay["track"] == track and replay["split"] != "dev":
                rows.append(event(
                    replay["entrant"], "v2.1 monitoring replay", V21_REPLAYS, replay_digest,
                    timestamp=replay["timestamp_ist"], evaluator=replay["purpose"],
                    score=verified_replay_score(replay), metric=SCORE_FIELDS[track], selector=f"replays/{index}",
                ))
        rows.sort(key=lambda row: (row["timestamp_ist"] or "", row["phase"], row["entrant"]))
        tracks[track] = {
            "status": status, "recorded_attempt_count": len(rows),
            "evaluation_count": sum(row["status"] != "failed" for row in rows), "evaluations": rows,
        }
    return {
        "$comment": "SPDX-License-Identifier: GPL-3.0-only", "schema_version": "1.0.0",
        "track_rename": {
            "date_ist": "2026-12-31",
            "note": "tracks/TRACK_RENAME.md",
            "renamed": {"growth-blind": "growth", "growth": "growth-legacy"},
            "scores_changed": False,
            "frozen_names_retained": [
                "tracks/growth/PREREGISTRATION.md", "tracks/growth/splits.json",
                "tracks/growth/DATA_LICENSES.md", "tracks/growth/receipts/*_sealed.json",
                "tracks/COMBINED_SCORE_SPEC.md", "tracks/norman-expression/PREREGISTRATION.md",
                "tracks/emeraldbay-chem/PREREGISTRATION_BENCH.json", "PREREG_EXTERNAL.md",
                "leaderboard/external-results.json", "leaderboard/external-receipts.zip",
                "leaderboard/supplemental-results.json",
            ],
        },
        "tracks": tracks,
        "v2_1_qualification": {
            "errata": "tracks/V2_1_ERRATA.md#emeraldbay-qualification",
            "previous": evidence["v2_0_0_qualification"],
            "emeraldbay-chem": {row["entrant"]: row["qualification_status"] for row in emerald["sealed"]},
            "combined": {row["model"]: row["qualification_status"]
                         for row in combined["eligible"] + combined["unqualified"]},
        },
    }


def render(payload):
    lines = [
        "<!-- SPDX-License-Identifier: GPL-3.0-only -->",
        "# Public spent-holdout ledger", "",
        "One row per publicly recorded entrant-and-split attempt, or per standalone confirmation. "
        "Per-budget draws are part of an attempt. Counts describe public evidence, with failed attempts "
        "shown separately from completed evaluations. A dash means the source does not give that field.", "",
        "Legacy scores shown per split are recorded k=0 MSE/MID ratios. Supplemental unit scores and "
        "the historical post-hoc overall figure are in the JSON. The EmeraldBay promotion ledger "
        "records two superseded hashes whose original bytes are unavailable. Its final confirmation "
        "and 12 baseline receipts remain available. Legacy archive member paths use `::`.", "",
        "The v2.1 monitoring replays are additional attempts. Their scores and resources are linked by "
        "record selector in the JSON. DEV replays are in the evidence and are outside the holdout counts. "
        "The qualification review uses frozen scores and adds no evaluations.", "",
        "**Track rename, 31 December 2026.** `growth-blind` is now `growth`, and the retired "
        "post-hoc growth track whose board is `leaderboard/LEADERBOARD.md` is now `growth-legacy`. "
        "This is a naming change only: no score, receipt, split or ranking moved, and nothing was rerun. "
        "Hash-locked preregistrations, splits and sealed receipts keep their original bytes, so they "
        "still read `growth-blind` and `growth_blind_score`. v2.0.0 and v2.1.0 are published with the "
        "old names, and links into those tags keep the names those tags use. "
        "[Rename note](TRACK_RENAME.md)", "",
        "[Machine-readable ledger](SPENT_HOLDOUT_LEDGER.json) · [Replay evidence](v2_1_replays.json) · "
        "[Track rename](TRACK_RENAME.md) · "
        "[v2.1 errata](V2_1_ERRATA.md) · [Release policy](../VERSIONING.md)", "",
    ]
    for track, data in payload["tracks"].items():
        lines.extend([
            f"## {track}", "",
            f"Status **{data['status']}**. {data['evaluation_count']} completed evaluations from "
            f"{data['recorded_attempt_count']} recorded attempts.", "",
            "| Entrant | Phase | Attempt status | Timestamp (IST) | Evaluator or attribution | Score or ratio | Receipt | SHA-256 |",
            "| --- | --- | --- | --- | --- | ---: | --- | --- |",
        ])
        for row in data["evaluations"]:
            score = row["score"]
            score = f"{score:.6g}" if isinstance(score, (float, int)) else ("by unit in JSON" if score else "—")
            path = row["receipt_path"]
            receipt = f"`{path}`" if path else "—"
            timestamp = row["timestamp_ist"] or "—"
            evaluator = row["evaluator_attribution"] or "—"
            lines.append(f"| {row['entrant']} | {row['phase']} | {row['status']} | {timestamp} | "
                         f"{evaluator} | {score} | {receipt} | `{row['receipt_sha256']}` |")
        lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        payload = build()
        check_or_write({
            TRACKS / "SPENT_HOLDOUT_LEDGER.json": json.dumps(payload, indent=2, allow_nan=False) + "\n",
            TRACKS / "SPENT_HOLDOUT_LEDGER.md": render(payload),
        }, args.check)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
