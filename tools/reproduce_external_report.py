"""Replay the public leaderboard from archived per-draw error summaries and receipts."""

import argparse
import re
from pathlib import Path
from shutil import copyfile, copyfileobj
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from threadpoolctl import threadpool_limits

from opal_bench.external.score import AMENDMENTS, ROOT, digest, load_json, protocol_hash

if __package__:
    from . import external_report
else:
    import external_report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--cellgemma-runs", type=Path, help="Completed local CellGemma scoring round")
    parser.add_argument("--archive", type=Path, help="Scoring receipt archive to replay")
    args = parser.parse_args(argv)
    leaderboard = ROOT / "leaderboard"

    with TemporaryDirectory() as work, ZipFile(args.archive or leaderboard / "external-receipts.zip") as archive:
        root = Path(work)
        protocol_entries = {f"protocol/{document}{suffix}" for document in AMENDMENTS
                            for suffix in (".md", ".sha256.json")}
        for entry in archive.infolist():
            if entry.filename in protocol_entries:
                continue
            if not re.fullmatch(r"(?:bundle\.json|(?:pilot|registered|cellgemma|burgold|frontier)/[A-Za-z0-9][A-Za-z0-9_. -]*\.json)",
                                entry.filename):
                raise ValueError(f"Unexpected receipt path: {entry.filename}")
            target = root / entry.filename
            target.parent.mkdir(exist_ok=True)
            with archive.open(entry) as source, target.open("xb") as destination:
                copyfileobj(source, destination)
        metadata = load_json(root / "bundle.json")
        registered = root / "registered"
        signature = protocol_hash()
        amendments = [protocol_hash(document) for document in AMENDMENTS]
        review = digest(registered / "source-review.json")
        for split in ("test", "fresh"):
            attempt = load_json(registered / f"{split}.locked-attempt.json")
            manifest = registered / f"{split}.manifest.json"
            registered_input = load_json(manifest)
            if (attempt["manifest_sha256"] != digest(manifest) or attempt["review_sha256"] != review
                    or registered_input["review_sha256"] != review or registered_input["protocol"] != signature
                    or registered_input["amendments"] != amendments):
                raise ValueError(f"Registered {split} receipts disagree with the protocol or input review")
            completion = load_json(registered / f"{split}.locked-complete.json")
            for name in completion["completed"]:
                config = attempt["methods"][name]
                receipt = load_json(registered / f"{split}.{name}.report.{config}.inputs.json")
                if (any(receipt[key] != registered_input[key] for key in ("files", "protocol", "code"))
                        or receipt["assets"] != registered_input["methods"][name]):
                    raise ValueError(f"Registered {split} inputs changed for {name}")

        stage = root / "output"
        stage.mkdir()
        board = stage / "LEADERBOARD.md"
        copyfile(leaderboard / board.name, board)
        cellgemma_runs = args.cellgemma_runs or root / "cellgemma"
        burgold = root / "burgold" / "replay.json"
        frontier = root / "frontier"
        with threadpool_limits(limits=1):
            external_report.main(["--runs", str(root / "pilot"), "--registered-runs", str(registered),
                                  "--hardware", metadata["hardware"], "--leaderboard", str(board),
                                  "--json", str(stage / "external-results.json"),
                                  *(["--cellgemma-runs", str(cellgemma_runs)] if cellgemma_runs.is_dir() else []),
                                  *(["--burgold-replay", str(burgold)] if burgold.is_file() else []),
                                  *(["--frontier-runs", str(frontier)] if frontier.is_dir() else [])])
        # Replace both outputs only after the whole report has validated.
        args.output.mkdir(parents=True, exist_ok=True)
        for name in ("LEADERBOARD.md", "external-results.json"):
            copyfile(stage / name, args.output / name)


if __name__ == "__main__":
    main()
