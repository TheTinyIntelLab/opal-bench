# SPDX-License-Identifier: GPL-3.0-only
"""Build the combined Opal-Bench leaderboard from sealed blind track indices."""

import argparse
import hashlib
import io
import json
import math
from pathlib import Path
import subprocess
import zipfile


TRACKS = Path(__file__).resolve().parent
ROOT = TRACKS.parent
TRACK_NAMES = ("growth", "norman-expression", "emeraldbay-chem")
ENTRANT_IDS = {
    "Opal v2": ("OPAL_V2_GROWTH", "OPAL_V2_NORMAN", "OPAL_V2_EMERALDBAY"),
    "Singles-ridge": ("SINGLES_RIDGE", "SINGLES_RIDGE", "SINGLES_RIDGE"),
    "Opal v1": ("OPAL_V1_GROWTH", "OPAL_V1_KERNEL", "OPAL_V1_EMERALDBAY"),
    "MID": ("MID", "MID", "MID"),
    "ADD": ("ADD", "ADD", "ADD"),
    "MAX_ABS": ("MAX_ABS", "MAX_ABS", "MAX_ABS"),
    "ZERO": ("ZERO", "ZERO", "ZERO"),
}
CAVEAT = (
    "Retrospective suite-level index: registered at 13:13 IST on 31 Dec 2026 after all three standalone "
    "tracks were scored (standalone tracks were individually preregistered). Point ranks are descriptive "
    "across heterogeneous track protocols; the three per-track scores remain the primary result."
)
BLIND_GROWTH_NOTE = (
    "Growth uses `tracks/growth`, an architecture-exposed, gene-disjoint refit evaluation "
    "(0 lab overlap, 0 gene overlap, 0 pair-key overlap; all weights refitted from scratch on 96,978 "
    "gene-purged pairs, while the four held-out screens belonged to the `clean16` architecture-design pool). "
    "Opal v2 uses its 17 bundled open-licence built-in features and carries a legacy growth symmetry discrepancy "
    "of 0.0235561 (pre-threshold run vs 1e-10 prospective requirement). Opal v1 uses blind sealed-split refits on all three tracks."
)
V2_HIST_NOTE = (
    "Historical reference only: Opal v2 (2.0.0) previously scored 157.446 on post-hoc growth in "
    "[89583b1](https://github.com/TheTinyIntelLab/opal-bench/blob/"
    "89583b1149e4258bdab9894bb2144e1d645e98e6/leaderboard/LEADERBOARD.md#post-hoc-frontier-round) "
    "(removed in [fa6cddc](https://github.com/TheTinyIntelLab/opal-bench/commit/"
    "fa6cddc071183d552b891adac506d8ed0f9b8504)), giving a historical comparison of 215.485. "
    "That row carries no official combined score or rank."
)


def read_json(path):
    return json.loads(path.read_bytes())


def historical_growth(provenance):
    commit = provenance["commit"]
    blobs = {}
    for source in (provenance["results"], provenance["receipt_archive"]):
        ref = f"{commit}:{source['path']}"
        resolved = subprocess.run(
            ["git", "rev-parse", "--verify", ref], cwd=ROOT, capture_output=True, text=True
        )
        if resolved.returncode:
            if "published_overall_score" in provenance:
                return float(provenance["published_overall_score"])
            raise ValueError(f"Historical growth requires local Git objects for {commit}. Fetch the repository history.")
        if resolved.stdout.strip() != source["git_blob"]:
            raise ValueError(f"Historical growth Git blob mismatch for {ref}")
        data = subprocess.check_output(["git", "cat-file", "blob", source["git_blob"]], cwd=ROOT)
        if hashlib.sha256(data).hexdigest() != source["sha256"]:
            raise ValueError(f"Historical growth SHA-256 mismatch for {ref}")
        blobs[source["path"]] = data

    archive = provenance["receipt_archive"]
    with zipfile.ZipFile(io.BytesIO(blobs[archive["path"]])) as receipts:
        for member, digest in archive["reports"].items():
            if hashlib.sha256(receipts.read(member)).hexdigest() != digest:
                raise ValueError(f"Historical growth report SHA-256 mismatch for {member}")

    results = json.loads(blobs[provenance["results"]["path"]])
    return next(
        row["score"] for row in results["post_hoc_frontier"]["overall"]["scores"]
        if row["model"] == provenance["entrant"] and row["post_hoc"] and row["registered_rank"] is None
    )


def build_leaderboard():
    spec = read_json(TRACKS / "COMBINED_SCORE_SPEC.sha256.json")
    if hashlib.sha256((TRACKS / "COMBINED_SCORE_SPEC.md").read_bytes()).hexdigest() != spec["sha256"]:
        raise ValueError("Combined score preregistration SHA-256 mismatch")

    growth_board = read_json(TRACKS / "growth/leaderboard.json")
    norman = read_json(TRACKS / "norman-expression/leaderboard.json")
    emeraldbay = read_json(TRACKS / "emeraldbay-chem/leaderboard.json")
    provenance = read_json(TRACKS / "historical_growth_provenance.json")

    growth_rows = {row["name"]: row for row in growth_board["sealed"]}
    # Frozen sealed receipts keep the pre-rename score field. See TRACK_RENAME.md.
    growth_scores = {k: r["growth_blind_score"] for k, r in growth_rows.items()}
    norman_rows = {row["name"]: row["holdout_fewshot"] for row in norman["holdout"]}
    norman_scores = {name: metrics["norman_score"] for name, metrics in norman_rows.items()}
    eb_rows = {row["entrant"]: row for row in emeraldbay["sealed"]}
    eb_scores = {name: row["sealed_score"] for name, row in eb_rows.items()}

    indices = (growth_scores, norman_scores, eb_scores)
    aliases = tuple(
        {ids[i]: model for model, ids in ENTRANT_IDS.items() if ids[i] is not None}
        for i in range(len(TRACK_NAMES))
    )
    entrants = {}
    for track, scores, names in zip(TRACK_NAMES, indices, aliases, strict=True):
        for source_id, score in scores.items():
            if not math.isfinite(score) or score <= 0:
                raise ValueError(f"Invalid {track} index for {source_id}")
            model = names.get(source_id, source_id)
            row = entrants.setdefault(model, {
                "model": model,
                "rank": None,
                "entrant_ids": dict.fromkeys(TRACK_NAMES),
                "track_scores": dict.fromkeys(TRACK_NAMES),
                "growth_protocol": None,
                "growth_zeroshot_geom_ratio": None,
                "growth_symmetry_max_diff": None,
                "qualification_status": "incomplete",
                "combined_score": None,
                "comparison_score": None,
                "emeraldbay_qualification_status": None,
            })
            if row["entrant_ids"][track] is not None:
                raise ValueError(f"Duplicate {track} entrant mapping for {model}: {source_id}")
            row["entrant_ids"][track] = source_id
            row["track_scores"][track] = score
            if track == "emeraldbay-chem":
                row["emeraldbay_qualification_status"] = eb_rows[source_id]["qualification_status"]
            if track == "growth":
                row["growth_protocol"] = "sealed_blind"
                row["growth_zeroshot_geom_ratio"] = growth_rows[source_id].get("zeroshot_k0_ratio")
                row["growth_symmetry_max_diff"] = growth_rows[source_id].get("symmetry_max_diff")

    grandfathered = {"ADD", "MID", "MAX_ABS", "ZERO", "Singles-ridge", "Opal v1"}
    eligible, unqualified, incomplete = [], [], []
    for row in entrants.values():
        g, n, e = row["track_scores"].values()
        if None in (g, n, e):
            incomplete.append(row)
            continue

        score = (g * n * e) ** (1 / 3)
        k0 = row["growth_zeroshot_geom_ratio"]
        if row["emeraldbay_qualification_status"] != "qualified":
            row["qualification_status"] = "below_emeraldbay_floor"
        elif row["model"] in grandfathered:
            row["qualification_status"] = "grandfathered_baseline"
        elif k0 is not None and k0 <= 1.0 and all(
            norman_rows[row["entrant_ids"]["norman-expression"]][metric] >= 100.0
            for metric in ("norman_score", "score_all", "score_de20")
        ):
            row["qualification_status"] = "qualified_legacy_symmetry" if (row["growth_symmetry_max_diff"] or 0.0) > 1e-10 else "qualified"
        else:
            row["qualification_status"] = "below_prospective_floor"

        if row["qualification_status"].startswith("below_"):
            row["comparison_score"] = score
            unqualified.append(row)
        else:
            row["combined_score"] = score
            eligible.append(row)

    eligible.sort(key=lambda row: (-row["combined_score"], row["model"]))
    for rank, row in enumerate(eligible, start=1):
        row["rank"] = rank
    unqualified.sort(key=lambda row: (-row["comparison_score"], row["model"]))
    incomplete.sort(key=lambda row: row["model"])

    hist_g = historical_growth(provenance)
    hist_n = norman_scores["OPAL_V2_NORMAN"]
    hist_e = eb_scores["OPAL_V2_EMERALDBAY"]
    historical = [{
        "model": "Opal v2 (historical post-hoc growth)",
        "rank": None,
        "entrant_ids": {
            "growth": provenance["entrant"],
            "norman-expression": "OPAL_V2_NORMAN",
            "emeraldbay-chem": "OPAL_V2_EMERALDBAY",
        },
        "track_scores": {
            "growth": hist_g,
            "norman-expression": hist_n,
            "emeraldbay-chem": hist_e,
        },
        "growth_protocol": "historical_post_hoc",
        "combined_score": None,
        "historical_combined_score": (hist_g * hist_n * hist_e) ** (1 / 3),
    }]

    return {
        "benchmark": "Opal-Bench",
        "spec_sha256": spec["sha256"],
        "qualification_amendment": "V2_1_ERRATA.md#emeraldbay-qualification",
        "growth_source": "tracks/growth/leaderboard.json",
        "growth_preregistration_sha256": growth_board["preregistration_sha256"],
        "caveat": CAVEAT,
        "historical_growth_provenance": provenance,
        "eligible": eligible,
        "unqualified": unqualified,
        "historical": historical,
        "ineligible": incomplete,
    }


def format_score(score):
    return "—" if score is None else f"{score:.3f}"


def render_table(rows, *, historical=False, unqualified=False):
    names = {
        "sealed_blind": "sealed blind",
        "registered": "registered",
        "post_hoc": "post-hoc",
        "historical_post_hoc": "historical post-hoc",
    }
    extra = " Historical comparison |" if historical else (" Unranked comparison |" if unqualified else "")
    status_col = "" if historical else " Qualification |"
    g_col = "Growth score" if historical else "growth"
    lines = [
        f"| Rank | Entrant | {g_col} | norman-expression | emeraldbay-chem | Combined |{extra} Growth protocol |{status_col}",
        "| ---: | --- | ---: | ---: | ---: | ---: |" + (" ---: |" if extra else "") + " --- |" + (" --- |" if status_col else ""),
    ]
    for row in rows:
        cells = [str(row["rank"] or "—"), row["model"]]
        cells.extend(format_score(row["track_scores"][track]) for track in TRACK_NAMES)
        cells.append(format_score(row["combined_score"]))
        if historical:
            cells.append(format_score(row["historical_combined_score"]))
        if unqualified:
            cells.append(format_score(row["comparison_score"]))
        cells.append(names.get(row["growth_protocol"], "—"))
        if not historical:
            cells.append(row["qualification_status"])
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def render_summary(board):
    return "\n\n".join((
        CAVEAT,
        "**Retrospective suite-level leaderboard (descriptive point ranks; architecture-exposed growth refit)**",
        render_table(board["eligible"]),
        BLIND_GROWTH_NOTE,
        "**Complete entries below the qualification floor**",
        "v2.1 requires the EmeraldBay component to beat ZERO with positive Track A k = 0 Pearson delta correlation. "
        "The unranked comparisons retain the same geometric mean. "
        "[v2.0.0 combined board](https://github.com/TheTinyIntelLab/opal-bench/blob/v2.0.0/tracks/combined_leaderboard.md)",
        render_table(board["unqualified"], unqualified=True),
        "**Historical post-hoc growth reference (unranked)**",
        render_table(board["historical"], historical=True),
        V2_HIST_NOTE,
    ))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify the generated files without writing")
    args = parser.parse_args()
    board = build_leaderboard()
    markdown = "\n\n".join((
        "# Main Opal-Bench score",
        "[Combined score specification (retrospective)](COMBINED_SCORE_SPEC.md) · [Machine-readable leaderboard](combined_leaderboard.json)",
        render_summary(board),
        "## Entrants without an eligible combined score",
        "An em dash marks a missing track. Growth uses `tracks/growth`; Norman and EmeraldBay use their sealed headline scores.",
        render_table(board["ineligible"]),
    ))
    outputs = {
        "combined_leaderboard.json": json.dumps(board, indent=2, ensure_ascii=False),
        "combined_leaderboard.md": markdown,
    }
    for name, content in outputs.items():
        path = TRACKS / name
        expected = (content + "\n").encode("utf-8")
        if args.check:
            if not path.is_file() or path.read_bytes() != expected:
                parser.exit(1, f"{path} is missing or out of date\n")
        else:
            path.write_bytes(expected)


if __name__ == "__main__":
    main()
