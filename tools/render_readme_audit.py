"""Render the growth-legacy audit from the archived external audit metadata."""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BEGIN = "<!-- begin generated audit -->"
END = "<!-- end generated audit -->"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    audit = json.loads((ROOT / "leaderboard/external-audit.json").read_text(encoding="utf-8"))
    overlap = audit["rebuilt_split_overlap"]
    attempts = audit["external_locked_attempts"]
    noise = audit["registered_noise_vs_mid"]
    disclosure = audit["disclosures"]
    parts = []
    for split, name in (("test", "Locked test"), ("fresh", "SHEN26")):
        track = overlap[split]
        estimate = noise[split]
        attempt = [row for path, row in attempts.items() if path.startswith(f"{split}.")]
        count = len(attempt)
        parts.append(
            f"- {name} shares {track['shared_genes']:,} of {track['holdout_genes']:,} genes, "
            f"{track['shared_pairs']:,} of {track['holdout_pairs']:,} pairs and "
            f"{len(track['labs_shared'])} labs with rebuilt development. Its noise ceiling "
            f"(replicate MSE / MID) is {estimate['covered_ratio_vs_mid']:.3f} over "
            f"{estimate['covered_units']} of {estimate['units']} units at k = 0. "
            f"The audit records {count} locked {'attempt' if count == 1 else 'attempts'}."
        )
    parts.extend([
        "",
        f"The audit found {len(audit['tracked_restricted_lab_hits'])} restricted-lab hits in tracked input tables. "
        + disclosure["leakage_checks"],
        "",
        disclosure["conflict_of_interest"],
        "",
        "[External audit record](leaderboard/external-audit.json)",
    ])
    if "supplemental_attempts" in audit:
        summary = audit["supplemental_attempts"]
        parts.extend([
            "",
            f"The supplemental evaluation completed {summary['completed']} methods across "
            f"{summary['attempted']} attempts, including {summary['earlier_attempts']} interrupted "
            "or failed attempts before a retry. [Supplemental receipts](leaderboard/supplemental-results.json)",
        ])
    path = ROOT / "GROWTH_LEGACY.md"
    original = path.read_text(encoding="utf-8")
    before, start, rest = original.partition(BEGIN)
    _, end, after = rest.partition(END)
    if not start or not end:
        parser.error("GROWTH_LEGACY.md audit markers are missing")
    rendered = before + BEGIN + "\n\n" + "\n".join(parts) + "\n\n" + END + after
    if args.check:
        if rendered != original:
            parser.error("Regenerate the audit with python -m tools.render_readme_audit")
    else:
        path.write_text(rendered, encoding="utf-8", newline="\r\n")


if __name__ == "__main__":
    main()
