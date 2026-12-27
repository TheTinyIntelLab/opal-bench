"""Run the registered retrospective comparison and regenerate the local report."""

import argparse
from pathlib import Path
import subprocess
import sys

from opal_bench.external import score

TRACK_FILES = {"test": "test_units.csv.gz", "fresh": "SHEN26.csv.gz"}
TRAINING_FILE = "bench_pairs.csv.gz"
REVIEW_MODE = "sole-researcher-retrospective"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", required=True, type=Path, help="Complete rebuilt cohort outside the repository")
    parser.add_argument("--output", required=True, type=Path, help="Local working directory for the registered round")
    parser.add_argument("--review", required=True, type=Path, help="Dated local source review with all three input hashes")
    parser.add_argument("--pilot-runs", required=True, type=Path, help="Existing shipped development pilot checkpoints")
    args = parser.parse_args(argv)

    files = (TRAINING_FILE, *TRACK_FILES.values())
    missing = [name for name in files if not (args.data / name).is_file()]
    if missing:
        parser.error("Registered cohort files are missing: " + ", ".join(missing))
    if args.output.resolve() == args.pilot_runs.resolve() or not args.pilot_runs.is_dir():
        parser.error("Use the existing pilot directory and a separate registered output directory")
    if any((args.output / f"{split}.locked-attempt.json").exists() for split in TRACK_FILES):
        parser.error("This output directory already has a holdout attempt. Preserve that attempt and its report.")
    if not args.review.is_file():
        parser.error("The rebuilt inputs need a dated source review")
    review = score.load_json(args.review)
    review_sha256 = score.digest(args.review)
    hashes = {name: score.digest(args.data / name) for name in files}
    if review.get("files") != hashes or review.get("review_mode") != REVIEW_MODE or not review.get("timestamp_ist"):
        parser.error("The source review must name the sole-researcher mode, date and exact rebuilt input hashes")
    for name in files:
        data_dir = score.ROOT / "data" / ("fresh" if name == TRACK_FILES["fresh"] else "redistributable")
        shipped = data_dir / name
        if shipped.is_file() and hashes[name] == score.digest(shipped):
            parser.error(f"{name} contains historical normalization")
    for split in TRACK_FILES:
        score._verify_locked_cohort(args.data, split)

    signature = score.protocol_hash()
    amendments = [score.protocol_hash(name) for name in score.AMENDMENTS]
    models = (*score.RULES, *score.METHODS, *score.LEGACY_HEADS, score.OPAL)
    command = [sys.executable, "-m", "opal_bench.external.score", "--data", str(args.data), "--output", str(args.output)]
    for name in models:
        command.extend(("--method", name))
    if not all((args.output / f"dev.{name}.footprint.json").is_file() for name in models):
        subprocess.run([*command, "--split", "dev"], check=True)

    inputs = {name: score.load_json(args.output / f"{name}.selection.json")["inputs"] for name in models}
    code = inputs[models[0]]["code"]
    if any(item["protocol"] != signature or item["files"] != {TRAINING_FILE: hashes[TRAINING_FILE]}
           or item["code"] != code for item in inputs.values()):
        raise ValueError("Development selection receipts disagree on the protocol, data or code")
    common = {"protocol": signature, "amendments": amendments, "normalization": "independent-singles-controls",
              "code": code, "methods": {name: item["assets"] for name, item in inputs.items()},
              "review_mode": REVIEW_MODE, "review_sha256": review_sha256}
    for split, filename in TRACK_FILES.items():
        lock = args.output / f"{split}.manifest.json"
        score.write_json(lock, {**common, "split": split,
                                "files": {name: hashes[name] for name in (TRAINING_FILE, filename)}})
        subprocess.run([*command, "--split", split, "--lock", str(lock)], check=True)

    # Write to a separate directory. The published board also carries the corrected replay and the post-hoc
    # frontier round, which this registered run does not reproduce. Use tools.reproduce_external_report to publish.
    report = args.output / "report"
    report.mkdir(exist_ok=True)
    subprocess.run([sys.executable, "-m", "tools.external_report", "--runs", str(args.pilot_runs),
                    "--registered-runs", str(args.output),
                    "--json", str(report / "external-results.json"),
                    "--out", str(report / "LEADERBOARD.md")], check=True)


if __name__ == "__main__":
    main()
