# SPDX-License-Identifier: GPL-3.0-only
"""Audit shipped data, registered splits, immutable receipts and submissions."""

import gzip
import hashlib
import json
from pathlib import Path
import sys
import subprocess

import pandas as pd

from submissions.validate_submission import check_restricted, is_link, validate
from tracks.build_spent_ledger import legacy_events
from tracks.governance import (
    LEGACY_HOLDOUT_LABS, PREREG, ROOT, SPLITS, frozen_footprint, published_score,
    read_json, receipt_paths, require, sha256,
)

# The handoff records original hashes for scripts whose checkout paths were adapted.
CHECKOUT_HASHES = {
    "emeraldbay-chem/baselines.py": "ad71d8465f2bb2bb958163a51fcbc5dd3b7312e49b3ecc838fae6a1f8bfb42c0",
    "emeraldbay-chem/eb_data.py": "72a0e47312b1107ce7c4f69a0e36d59cdeb9012ac7e576a3fd43826778ee6f91",
    "emeraldbay-chem/harness.py": "1c456c2c26205967a5abcde3309d8b98fedb8c5be97e60b859344375f76b8c21",
    "emeraldbay-chem/run_worker.py": "35783431f9b114ddb2af434542374a8c70e24cda9c9875cd7d0c70435cc4d934",
    "norman-expression/audit_v1_frozen.py": "69b1527665353e999e8c007485db1b96ae7a2816312572266f1ea6e59b645f1d",
    "norman-expression/baselines.py": "932dbce2607088d2a6a1c4658bf84df9993cf0bff1dafb50f22b3bdec1bc52cc",
    "norman-expression/build_splits.py": "41616c5da001073b11e63cd8c4a407b88d4ac83b7218673db5fbb4e665c44bc5",
    "norman-expression/run_baselines.py": "9f338eff19d1ec04f0f07caa263979e1194ce7d795478469d66329a42aeb8fb8",
    "norman-expression/scorer.py": "47589ce0e3264ecb2befb06acd94c0cc4a559460be12bed3f281c9e961ce5cf0",
}
# Both ledger entries point to the overwritten filename. See the frozen research record.
SUPERSEDED_EMERALDBAY = {
    "2026-12-31T09:59:58+05:30": "61c78f255fccbff5024e16a61101c87c2ce1e9ef64239e50e1b5e6646a803217",
    "2026-12-31T10:12:46+05:30": "2199f1a5aedd5ed88121c5a8cdb7c78a6aed859c607453a90c32f44e5f08b475",
}
CHEM_LEDGER = "records/SPENT_HOLDOUT_LEDGER.json"


def verify_hash(path, expected):
    require(path.is_file() and not is_link(path) and sha256(path) == expected, f"SHA-256 mismatch: {path}")


def audit_locks(root):
    tracks = root / "tracks"
    for directory, lock in ((root, "PREREG_EXTERNAL.sha256.json"),
                            (tracks, "COMBINED_SCORE_SPEC.sha256.json")):
        data = read_json(directory / lock)
        verify_hash(directory / data["file"], data["sha256"])

    for track, local_input, supplied_path in (
        ("growth-blind", "bench_pairs.csv.gz", root / "data/redistributable/bench_pairs.csv.gz"),
        ("norman-expression", "norman_log2.npz", None),
    ):
        directory = tracks / track
        lock = read_json(directory / "PREREGISTRATION.sha256.json")
        require(set(lock["files"]) == {PREREG[track], SPLITS[track], "DATA_LICENSES.md", local_input},
                f"Incomplete preregistration lock: {track}")
        for name, digest in lock["files"].items():
            path = supplied_path if name == local_input else directory / name
            if path is not None:
                verify_hash(path, digest)
        split = read_json(directory / SPLITS[track])
        require(split["data_sha256"] == lock["files"][local_input], f"Data lock mismatch: {track}")
        if track == "growth-blind":
            require(lock["preregistration_sha256"] == lock["files"][PREREG[track]],
                    "Growth-blind preregistration hash fields disagree")

    chem = tracks / "emeraldbay-chem"
    digest, name = (chem / "PREREGISTRATION_BENCH.sha256").read_text(encoding="ascii").split()
    require(name == PREREG["emeraldbay-chem"], "Unexpected EmeraldBay preregistration lock target")
    verify_hash(chem / name, digest)
    for track, expected_count in (("norman-expression", 36), ("emeraldbay-chem", 37)):
        directory = tracks / track
        files = read_json(directory / "PROVENANCE.json")["files"]
        require(len(files) == expected_count, f"Incomplete handoff manifest: {track}")
        for name, record in files.items():
            verify_hash(directory / name, CHECKOUT_HASHES.get(f"{track}/{name}", record["handoff_sha256"]))


def audit_data(root):
    # Track metadata is audited separately. Any newly shipped binary format needs a reader.
    data_root = root / "data"
    trees = [data_root, *(root / "tracks").glob("*/data")]
    inventory = subprocess.check_output(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"], cwd=root,
    ).decode("utf-8").split("\0")
    legacy_aggregates = {"leaderboard/external-receipts.zip", "leaderboard/rows.csv.gz"}
    verify_hash(root / "leaderboard/rows.csv.gz",
                "b38f0e86021299f1e89afa014611173a4f51eb30b5d81f18641e35e3abf3892b")
    paths = [root / name for name in inventory if name]
    for path in paths:
        name = path.relative_to(root).as_posix()
        check_restricted(name, "shipped path")
        if (path.suffix.lower() in {".csv", ".tsv", ".gz", ".parquet", ".npz", ".npy", ".h5ad",
                                     ".zip", ".pkl", ".pt", ".safetensors", ".hdf5", ".mtx", ".rds"}
                and name not in legacy_aggregates):
            require(any(path.is_relative_to(tree) for tree in trees), f"Shipped data outside audit roots: {name}")
    for tree in trees:
        for path in (path for path in paths if path.is_relative_to(tree)):
            require(not is_link(path), f"Linked data path: {path}")
            if path.is_dir():
                continue
            name = path.relative_to(root).as_posix()
            check_restricted(name, name)
            if name == "tracks/emeraldbay-chem/data/splits_locked.json":
                continue
            if path.suffix == ".json" and name.endswith("/provenance_shards.json"):
                check_restricted(path.read_text(encoding="utf-8"), name)
                continue
            require(path.name.endswith((".csv", ".csv.gz", ".tsv", ".tsv.gz")),
                    f"Shipped data format has no audit reader: {name}")
            if path.suffix == ".gz":
                with gzip.open(path, "rt", encoding="utf-8") as stream:
                    check_restricted(stream.read(), name)
            else:
                check_restricted(path.read_text(encoding="utf-8"), name)
    for path, expected in (("data/redistributable/test_units.csv.gz", {"BURGOLD25"}),
                           ("data/fresh/SHEN26.csv.gz", {"SHEN26"})):
        labs = set(pd.read_csv(root / path, usecols=["lab"]).lab)
        require(labs == expected, f"Legacy shipped holdout lab mismatch: {path}")


def audit_splits(root):
    tracks = root / "tracks"
    for track, filename in SPLITS.items():
        split = read_json(tracks / track / filename)
        active = {k: v for k, v in split.items() if k != "excluded_spent_or_restricted"}
        check_restricted(json.dumps(active), f"{track} active split")

        if track == "growth-blind":
            train, held = set(split["train_labs"]), set(split["held_labs"])
            require(not (train & held), "Growth-blind lab overlap")
            require(not ((train | held) & LEGACY_HOLDOUT_LABS),
                    "Historical or restricted screen in growth-blind split")
            pairs = pd.read_csv(root / "data/redistributable/bench_pairs.csv.gz", usecols=["lab", "key", "a", "b"])
            held_rows = pairs[pairs.lab.isin(held)]
            train_rows = pairs[pairs.lab.isin(train)]
            held_genes = set(held_rows.a) | set(held_rows.b)
            train_rows = train_rows[~(train_rows.a.isin(held_genes) | train_rows.b.isin(held_genes))]
            train_genes = set(train_rows.a) | set(train_rows.b)
            require(not (train_genes & held_genes), "Growth-blind gene overlap")
            require(not (set(train_rows.key) & set(held_rows.key)), "Growth-blind pair overlap")
            for key, rows, genes in (("held", held_rows, held_genes), ("train", train_rows, train_genes)):
                digest = hashlib.sha256("\n".join(sorted(genes)).encode()).hexdigest()
                require(digest == split[f"{key}_genes_sha256"], f"Growth-blind {key} gene-set digest mismatch")
                counts = split["held_pair_counts" if key == "held" else "train_pair_counts_purged"]
                require(rows.lab.value_counts().to_dict() == counts, f"Growth-blind {key} lab counts mismatch")
            require(not any(split["disjointness_verified"].values()), "Growth-blind frozen split reports overlap")
        elif track == "norman-expression":
            dev, held = set(split["dev_idx"]), set(split["holdout_idx"])
            require(not (dev & held) and dev | held == set(range(split["n_pairs"])),
                    "Norman development/holdout overlap or incomplete partition")
            require(sorted(i for indices in split["holdout_regimes"].values() for i in indices) == sorted(held),
                    "Norman holdout regimes do not partition the holdout")
            for folds in ("dev_gene_folds", "dev_pair_folds"):
                for fold in split[folds]:
                    train = set(fold["train_idx"])
                    evaluation = [i for key, values in fold.items() if key.startswith("eval_") for i in values]
                    require(len(evaluation) == len(set(evaluation))
                            and train.isdisjoint(evaluation) and train | set(evaluation) == dev,
                            f"Norman CV fold leakage or incomplete partition: {folds}/{fold['fold']}")
            for name, expected in (("dev_fewshot", dev), ("holdout_fewshot", held)):
                for k, draws in split[name].items():
                    for draw in draws:
                        train, evaluation = set(draw["train_idx"]), set(draw["eval_idx"])
                        require(len(train) == int(k) and train <= dev and train.isdisjoint(evaluation)
                                and evaluation == expected - train, f"Norman {name} draw overlap")
        else:
            dev, held = set(split["dev_contexts"]), set(split["sealed_contexts"])
            require(not (dev & held) and len(dev) + len(held) == split["n_valid_contexts"],
                    "EmeraldBay development/sealed cell-line overlap or incomplete partition")
            require(set(split["dev_cv_folds"]) == dev and set(split["dev_cv_folds"].values()) == set(range(6)),
                    "EmeraldBay CV folds include non-development contexts or the fold labels differ")


def audit_receipts(root):
    tracks = root / "tracks"
    for track in SPLITS:
        directory = tracks / track
        prereg_path = directory / PREREG[track]
        prereg = sha256(prereg_path)
        split_path = directory / SPLITS[track]
        splits = sha256(split_path)
        split = read_json(split_path)
        chem = track == "emeraldbay-chem"
        ledger = read_json(directory / (CHEM_LEDGER if chem else "SPENT_HOLDOUT_LEDGER.json"))
        if chem:
            preregistration = read_json(prereg_path)
            require(preregistration["splits_sha256"] == splits, "EmeraldBay preregistration split hash mismatch")
            require(ledger["splits_sha256"] == splits and ledger["bench_preregistration_sha256"] == prereg,
                    "EmeraldBay ledger lock mismatch")
            ledger = ledger["sealed_evaluations"]
        by_name = {path.name: path for path in receipt_paths(root, track)}
        verified = set()
        for row in ledger:
            recorded = row["receipt_file"] if track == "growth-blind" else row["receipt_path"]
            name = Path(recorded).name
            require(recorded.endswith(f"receipts/{name}") and name in by_name,
                    f"Missing sealed ledger receipt: {recorded}")
            expected = row["receipt_sha256"]
            if (chem and name == "OPAL_V2_EMERALDBAY__sealed.json" and
                    SUPERSEDED_EMERALDBAY.get(row["timestamp_ist"]) == expected):
                continue
            verify_hash(by_name[name], expected)
            rec = read_json(by_name[name])
            score_field = {"growth-blind": "growth_blind_score", "norman-expression": "norman_score",
                           "emeraldbay-chem": "emeraldbay_chem_score"}[track]
            entrant = "entrant" if chem else "name"
            require(name not in verified and rec[entrant] == row[entrant]
                    and published_score(track, rec) == row[score_field],
                    f"Sealed ledger identity, uniqueness or score mismatch: {recorded}")
            verified.add(name)
        if chem:
            require(verified == {"OPAL_V2_EMERALDBAY__sealed.json"},
                    "EmeraldBay confirmation ledger is missing its verified final run")
        else:
            require(verified == by_name.keys(), f"Sealed ledger coverage mismatch: {track}")
        for path in sorted((directory / "receipts").glob("*.json")):
            rec = read_json(path)
            hashes = rec["receipt_hashes"] if chem else rec
            require(hashes["splits_sha256"] == splits, f"Receipt split hash mismatch: {path}")
            key = "prereg_sha256" if chem else "preregistration_sha256"
            if track != "norman-expression" or key in hashes:
                require(hashes[key] == prereg, f"Receipt preregistration hash mismatch: {path}")
            recorded_data = hashes["data_npz_sha256"] if chem else rec["data_sha256"]
            expected_data = preregistration["data_npz_sha256"] if chem else split["data_sha256"]
            require(recorded_data == expected_data, f"Receipt data hash mismatch: {path}")
            if path.name in by_name:
                frozen_footprint(track, rec)


def audit(root=ROOT):
    audit_data(root)
    audit_splits(root)
    audit_locks(root)
    audit_receipts(root)
    legacy_events(root)
    submissions = root / "submissions"
    example_dirs = sorted((submissions / "examples").iterdir())
    require(example_dirs, "No worked examples")
    for example in example_dirs:
        require(example.is_dir() and not is_link(example), f"Unexpected examples entry: {example}")
        validate(example, root=root)
    for manifest in sorted(submissions.rglob("submission.json")):
        if manifest.parent == submissions / "template":
            for path in manifest.parent.iterdir():
                require(path.is_file() and not is_link(path), f"Invalid legacy template file: {path}")
                check_restricted(path.read_text(encoding="utf-8"), path)
        elif manifest.parent not in example_dirs:
            validate(manifest.parent, root=root, smoke=False)


def main():
    try:
        audit()
    except (ValueError, KeyError, OSError, SyntaxError, subprocess.SubprocessError) as exc:
        print(f"Benchmark audit failed: {exc}", file=sys.stderr)
        return 1
    print("Benchmark audit passed. Historical exceptions are documented in BENCHMARK_SPEC.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
