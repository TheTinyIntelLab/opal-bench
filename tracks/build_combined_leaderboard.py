# SPDX-License-Identifier: GPL-3.0-only
"""Build the combined Opal-Bench leaderboard from sealed blind track indices."""

import argparse
import hashlib
import json
import math
from pathlib import Path


TRACKS = Path(__file__).resolve().parent
TRACK_NAMES = ("growth", "norman-expression", "emeraldbay-chem")
ENTRANT_IDS = {
    "Singles-ridge": ("SINGLES_RIDGE", "SINGLES_RIDGE", "SINGLES_RIDGE"),
    "Opal v1": ("OPAL_V1_GROWTH", "OPAL_V1_KERNEL", "OPAL_V1_EMERALDBAY"),
    "MID": ("MID", "MID", "MID"),
    "ADD": ("ADD", "ADD", "ADD"),
    "MAX_ABS": ("MAX_ABS", "MAX_ABS", "MAX_ABS"),
    "ZERO": ("ZERO", "ZERO", "ZERO"),
}
INELIGIBILITY_REASONS = {
    "CHEMCPA_STYLE": (
        "Modality-ineligible (chem-only): requires RDKit small-molecule chemical fingerprints (SMILES) "
        "and Hill drug doses, which do not exist on CRISPR gene-perturbation tracks (growth, norman-expression). "
        "Zeroing those inputs would collapse it into PCA_LINEAR_RIDGE."
    ),
    "DEEPCE_MULTIDCP_STYLE": (
        "Modality-ineligible (chem-only): requires RDKit small-molecule chemical fingerprints (SMILES) "
        "gated against multi-cell-line basal context expression, which do not exist on growth or single-context K562 norman-expression."
    ),
}
FORMULA_LINE = (
    "**Formula:** `Combined Score = (growth * norman-expression * emeraldbay-chem) ** (1 / 3)` "
    "(equally weighted geometric mean of the three sealed blind track indices; higher is better)."
)
CROSS_TRACK_NOTE = (
    "Cross-track completions were scored on 1 January 2027, after the original sealed scores were public. All three sealed holdouts had already been spent by the original entrants, so these added evaluations are monitoring runs on spent holdouts, not fresh blind confirmations. On growth, the expression-track models are scalar adaptations of the source method: the latent-space models collapse to rank-1 features of the two single-gene growth values, and GEARS_LITE_CPU loses its coexpression graph because the held-out genes are disjoint from training. Each receipt records its adaptation in the spec field. Every score on this board is the measured sealed result, including weak ones."
)
CAVEAT = (
    "Retrospective suite-level index: registered at 13:13 IST on 31 Dec 2026 after all three standalone "
    "tracks were scored (standalone tracks were individually preregistered). Point ranks are descriptive "
    "across heterogeneous track protocols; the three per-track scores remain the primary result."
)
BLIND_GROWTH_NOTE = (
    "Growth uses `tracks/growth`, an architecture-exposed, gene-disjoint refit evaluation "
    "(0 lab overlap, 0 gene overlap, 0 pair-key overlap; all weights refitted from scratch on 96,978 "
    "gene-purged pairs, while the four held-out screens belonged to the `clean16` architecture-design pool). "
    "Opal v1 uses blind sealed-split refits on all three tracks. "
    "The `Qualification` column records each entrant's v2.1 status (v2.1 requires the EmeraldBay component "
    "to beat ZERO with positive Track A k = 0 Pearson delta correlation, and prospective entrants to beat "
    "zero-shot MID on growth and ADD on all Norman sub-scores)."
)


def read_json(path):
    return json.loads(path.read_bytes())


def build_leaderboard():
    spec = read_json(TRACKS / "COMBINED_SCORE_SPEC.sha256.json")
    if hashlib.sha256((TRACKS / "COMBINED_SCORE_SPEC.md").read_bytes()).hexdigest() != spec["sha256"]:
        raise ValueError("Combined score preregistration SHA-256 mismatch")

    growth_board = read_json(TRACKS / "growth/leaderboard.json")
    norman = read_json(TRACKS / "norman-expression/leaderboard.json")
    emeraldbay = read_json(TRACKS / "emeraldbay-chem/leaderboard.json")

    growth_rows = {row["name"]: row for row in growth_board["sealed"]}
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
                "ineligibility_reason": None,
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
    combined, eligible, unqualified, incomplete = [], [], [], []
    for row in entrants.values():
        g, n, e = row["track_scores"].values()
        if None in (g, n, e):
            row["ineligibility_reason"] = INELIGIBILITY_REASONS.get(
                row["model"], "Missing one or more sealed track evaluations."
            )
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
            row["qualification_status"] = (
                "qualified_legacy_symmetry" if (row["growth_symmetry_max_diff"] or 0.0) > 1e-10 else "qualified"
            )
        else:
            row["qualification_status"] = "below_prospective_floor"

        row["combined_score"] = score
        combined.append(row)
        if row["qualification_status"].startswith("below_"):
            row["comparison_score"] = score
            unqualified.append(dict(row))
        else:
            eligible.append(dict(row))

    combined.sort(key=lambda row: (-row["combined_score"], row["model"]))
    for rank, row in enumerate(combined, start=1):
        row["rank"] = rank
    eligible.sort(key=lambda row: (-row["combined_score"], row["model"]))
    for rank, row in enumerate(eligible, start=1):
        row["rank"] = rank
    unqualified.sort(key=lambda row: (-row["comparison_score"], row["model"]))
    for row in unqualified:
        row["rank"] = None
    incomplete.sort(key=lambda row: row["model"])

    return {
        "benchmark": "Opal-Bench",
        "formula": "(growth * norman-expression * emeraldbay-chem) ** (1 / 3)",
        "spec_sha256": spec["sha256"],
        "qualification_amendment": "V2_1_ERRATA.md#emeraldbay-qualification",
        "growth_source": "tracks/growth/leaderboard.json",
        "growth_preregistration_sha256": growth_board["preregistration_sha256"],
        "caveat": CAVEAT,
        "combined": combined,
        "eligible": eligible,
        "unqualified": unqualified,
        "ineligible": incomplete,
    }


def format_score(score):
    return "—" if score is None else f"{score:.3f}"


def render_table(rows, *, show_reason=False):
    names = {
        "sealed_blind": "sealed blind",
        "registered": "registered",
        "post_hoc": "post-hoc",
    }
    if show_reason:
        lines = [
            "| Rank | Entrant | growth | norman-expression | emeraldbay-chem | Combined | Reason |",
            "| ---: | --- | ---: | ---: | ---: | ---: | --- |",
        ]
        for row in rows:
            cells = [str(row["rank"] or "—"), row["model"]]
            cells.extend(format_score(row["track_scores"][track]) for track in TRACK_NAMES)
            cells.append(format_score(row["combined_score"]))
            cells.append(row.get("ineligibility_reason") or "—")
            lines.append("| " + " | ".join(cells) + " |")
        return "\n".join(lines)

    lines = [
        "| Rank | Entrant | growth | norman-expression | emeraldbay-chem | Combined | Growth protocol | Qualification |",
        "| ---: | --- | ---: | ---: | ---: | ---: | --- | --- |",
    ]
    for row in rows:
        cells = [str(row["rank"] or "—"), row["model"]]
        cells.extend(format_score(row["track_scores"][track]) for track in TRACK_NAMES)
        cells.append(f"**{format_score(row['combined_score'])}**" if row["combined_score"] is not None else "—")
        cells.append(names.get(row["growth_protocol"], "—"))
        cells.append(row["qualification_status"])
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def render_summary(board):
    parts = [
        FORMULA_LINE,
        CAVEAT,
        "**Main Opal-Bench combined leaderboard (all 3-track entrants; descriptive point ranks)**",
        render_table(board["combined"]),
        BLIND_GROWTH_NOTE,
        CROSS_TRACK_NOTE,
    ]
    if board["ineligible"]:
        parts.extend((
            "**Entrants genuinely ineligible for a combined score**",
            "An em dash marks a missing track. These entrants require chemical-structure or multi-cell-line inputs that do not exist on the CRISPR gene-perturbation tracks and are never imputed.",
            render_table(board["ineligible"], show_reason=True),
        ))
    return "\n\n".join(parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify the generated files without writing")
    args = parser.parse_args()
    board = build_leaderboard()
    markdown = "\n\n".join((
        "# Main Opal-Bench score",
        "[Combined score specification (retrospective)](COMBINED_SCORE_SPEC.md) · [Machine-readable leaderboard](combined_leaderboard.json)",
        render_summary(board),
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
