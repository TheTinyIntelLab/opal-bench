# SPDX-License-Identifier: GPL-3.0-only
"""Audit shipped data, registered splits, immutable receipts and submissions."""

import argparse
import gzip
import hashlib
import json
from pathlib import Path
import sys
import subprocess

import pandas as pd

from submissions.validate_submission import check_restricted, is_link, validate, validate_numerical_environment
from tracks.build_spent_ledger import legacy_events
from tracks.governance import (
    FOOTPRINT_CORRECTIONS, LEGACY_HOLDOUT_LABS, PREREG, ROOT, SPLITS, V21_REPLAYS,
    frozen_footprint, published_score, read_json, receipt_paths, require, sha256,
    verified_replay_score, verify_measurements,
)

# The handoff records original hashes. Pin the corresponding checkout files, including the v2.1 scorer amendments
# and the thread pin and numerical-environment record, which leave the scoring mathematics unchanged, and the
# boards and ledgers from which an unreleased model's rows were withdrawn.
CHECKOUT_HASHES = {
    "emeraldbay-chem/TRACK_SPEC.md": "6525632802b82748f62af277a262ca7ddd30ed9d0d1d87d33851b2f127156bfe",
    "emeraldbay-chem/baselines.py": "c13b48db960d560fef9cfba041b9edaafd5382946b1daca80c826f47817e81aa",
    "emeraldbay-chem/eb_data.py": "8f5ff2c48cc9aafffa3af83f5a130fc70e229a965487c87a67b023e91da6a3fc",
    "emeraldbay-chem/harness.py": "25dc914d9dfe532704148d2c626096d7ed0598b0aa199730bb1c60f9f89407eb",
    "emeraldbay-chem/records/RESEARCH_RECORD.md": "9c340a09cd3f6412a025b5b34faa5ee70ddf1916b30cc23d2e44b261cba2adbc",
    "emeraldbay-chem/records/SPENT_HOLDOUT_LEDGER.json": "2e0e37005e4f73bd9c6ac1223e7c37bf11319f8e853feb28def47e2eadb4e304",
    "emeraldbay-chem/run_worker.py": "9df29a1387e8931e7daf561fb78df04c3c95d5c8b47f9ef1dcb0d470fb1a6df1",
    "norman-expression/SPENT_HOLDOUT_LEDGER.json": "80f599472279723ee3d5df0503e8d1fed192595b426d600af1aa86ed599cc1f5",
    "norman-expression/audit_v1_frozen.py": "11d3627b4821d70c1dbc74f90c1f57395d78e17423295fe336a4f6a3663918fc",
    "norman-expression/baselines.py": "9b983421f0050625a7f9d5344767772495c13d37ad72568df19738b3339588cf",
    "norman-expression/build_splits.py": "41616c5da001073b11e63cd8c4a407b88d4ac83b7218673db5fbb4e665c44bc5",
    "norman-expression/leaderboard.json": "060aeb85a39f571ab6c703990d5dbe2545c4b5596e35bb484d5fa88c81fad31c",
    "norman-expression/leaderboard.md": "c2ae0085c0075b01bef3dc616cefee75df819400b1d9ac4d6288bb0470bdc9b3",
    "norman-expression/run_baselines.py": "9f338eff19d1ec04f0f07caa263979e1194ce7d795478469d66329a42aeb8fb8",
    "norman-expression/scorer.py": "42a912e9f399f12d26de0e87e017aa14d2b015d1b8667e52d0f892bfdf70992d",
}
# The v2.1 EmeraldBay replays ran this harness, before the numerical-environment record was added.
REPLAY_SCORER_SHA256 = "58f5bb0359b68728616ecce96d8e1da1d52db8172048019bc214485898d8fef9"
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
        ("growth", "bench_pairs.csv.gz", root / "data/redistributable/bench_pairs.csv.gz"),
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
        if track == "growth":
            require(lock["preregistration_sha256"] == lock["files"][PREREG[track]],
                    "Growth preregistration hash fields disagree")

    chem = tracks / "emeraldbay-chem"
    digest, name = (chem / "PREREGISTRATION_BENCH.sha256").read_text(encoding="ascii").split()
    require(name == PREREG["emeraldbay-chem"], "Unexpected EmeraldBay preregistration lock target")
    verify_hash(chem / name, digest)
    for track, expected_count in (("norman-expression", 34), ("emeraldbay-chem", 35)):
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

        if track == "growth":
            train, held = set(split["train_labs"]), set(split["held_labs"])
            require(not (train & held), "Growth lab overlap")
            require(not ((train | held) & LEGACY_HOLDOUT_LABS),
                    "Historical or restricted screen in the growth split")
            pairs = pd.read_csv(root / "data/redistributable/bench_pairs.csv.gz", usecols=["lab", "key", "a", "b"])
            held_rows = pairs[pairs.lab.isin(held)]
            train_rows = pairs[pairs.lab.isin(train)]
            held_genes = set(held_rows.a) | set(held_rows.b)
            train_rows = train_rows[~(train_rows.a.isin(held_genes) | train_rows.b.isin(held_genes))]
            train_genes = set(train_rows.a) | set(train_rows.b)
            require(not (train_genes & held_genes), "Growth gene overlap")
            require(not (set(train_rows.key) & set(held_rows.key)), "Growth pair overlap")
            for key, rows, genes in (("held", held_rows, held_genes), ("train", train_rows, train_genes)):
                digest = hashlib.sha256("\n".join(sorted(genes)).encode()).hexdigest()
                require(digest == split[f"{key}_genes_sha256"], f"Growth {key} gene-set digest mismatch")
                counts = split["held_pair_counts" if key == "held" else "train_pair_counts_purged"]
                require(rows.lab.value_counts().to_dict() == counts, f"Growth {key} lab counts mismatch")
            require(not any(split["disjointness_verified"].values()), "Growth frozen split reports overlap")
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
        # Receipts frozen before the numerical-environment record keep their exact bytes.
        frozen_bytes = {row["receipt_sha256"] for row in ledger}
        if track != "growth":
            frozen_bytes |= {record["handoff_sha256"] for name, record in
                             read_json(directory / "PROVENANCE.json")["files"].items()
                             if name.startswith("receipts/") and "path_edit" not in record}
        verified = set()
        for row in ledger:
            recorded = row["receipt_file"] if track == "growth" else row["receipt_path"]
            name = Path(recorded).name
            require(recorded.endswith(f"receipts/{name}") and name in by_name,
                    f"Missing sealed ledger receipt: {recorded}")
            expected = row["receipt_sha256"]
            verify_hash(by_name[name], expected)
            rec = read_json(by_name[name])
            score_field = {"growth": "growth_blind_score", "norman-expression": "norman_score",
                           "emeraldbay-chem": "emeraldbay_chem_score"}[track]
            entrant = "entrant" if chem else "name"
            require(name not in verified and rec[entrant] == row[entrant]
                    and published_score(track, rec) == row[score_field],
                    f"Sealed ledger identity, uniqueness or score mismatch: {recorded}")
            verified.add(name)
        if chem:
            # The EmeraldBay promotion ledger holds no entrant: its only candidate was an
            # unreleased model that has been withdrawn. Its 12 baseline receipts stand alone.
            require(verified == set(), "EmeraldBay confirmation ledger lists an unexpected run")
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
            if "numerical_environment" in rec:
                validate_numerical_environment(rec["numerical_environment"], root)
            else:
                require(sha256(path) in frozen_bytes,
                        f"New receipt lacks a numerical_environment record: {path}")


def audit_replays(root):
    replays = read_json(root / V21_REPLAYS)["replays"]
    expected = {
        (track, path.name) for track in SPLITS
        for path in (root / "tracks" / track / "receipts").glob("*.json")
        if (track == "emeraldbay-chem" and read_json(path)["footprint"].get("measurement_scope") != "full-a-d-process-cpu-v1") or path.name.startswith("MAX_ABS_")
    }
    seen = set()
    for replay in replays:
        track = replay["track"]
        path = root / replay["frozen_receipt"]
        key = track, path.name
        require(key in expected and key not in seen
                and path.parent == root / "tracks" / track / "receipts",
                f"Unexpected replay source: {path}")
        seen.add(key)
        verify_hash(path, replay["frozen_receipt_sha256"])
        frozen = read_json(path)
        require(replay["entrant"] == frozen.get("entrant", frozen.get("name"))
                and replay["split"] == frozen.get("split", frozen.get("mode")),
                f"Replay identity mismatch: {path}")
        before_score = (frozen["dev_fewshot"]["norman_score"] if track == "norman-expression"
                        and replay["split"] == "dev" else published_score(track, frozen))
        require(replay["score_before"] == before_score, f"Replay source score mismatch: {path}")
        verified_replay_score(replay)
        if track == "emeraldbay-chem":
            measures = replay["footprint_after"]
            require(replay["footprint_before"] == frozen["footprint"]
                    and measures["measurement_scope"] == "full-a-d-process-cpu-v1"
                    and measures["within_caps"]
                    and measures["total_cpu_s"] <= 600 and measures["peak_ram_mb"] <= 8192,
                    f"Replay measurement mismatch: {path}")
            verify_measurements({key: measures[key] for key in (
                "n_params", "raw_bytes", "gzip_bytes", "construct_cpu_s", "fit_cpu_s", "adapt_cpu_s",
                "infer_cpu_s", "total_cpu_s", "infer_ms_per_pair", "peak_ram_mb", "total_wall_s",
                "symmetry_max_abs_diff", "infer_pairs",
            )})
            # The harness stores round(1000 * infer_cpu_s / infer_pairs, 6) and round(infer_cpu_s, 6).
            rate = 1000.0 * measures["infer_cpu_s"] / max(measures["infer_pairs"], 1)
            rounding = 1000.0 * 5e-7 / max(measures["infer_pairs"], 1) + 5e-7 + 1e-12
            require(abs(measures["infer_ms_per_pair"] - rate) <= rounding,
                    f"Replay latency disagrees with inference CPU and query count: {path}")
            require(measures["infer_pairs"] > 0
                    and sum(measures[f"{stage}_cpu_s"] for stage in ("construct", "fit", "adapt", "infer"))
                    <= measures["total_cpu_s"] + 0.000003
                    and replay["scorer_sha256"] == REPLAY_SCORER_SHA256,
                    f"Replay scope or scorer mismatch: {path}")
            require(replay["prediction_hashes_before"] == frozen["receipt_hashes"]["predictions_sha256"],
                    f"Replay source predictions mismatch: {path}")
            if replay["entrant"] == "MAX_ABS":
                require(replay["prediction_hashes_after"] == replay["prediction_hashes_before"],
                        f"MAX_ABS replay predictions mismatch: {path}")
        if replay["entrant"] == "MAX_ABS":
            require(replay["score_before"] == replay["score_after"] and not replay["metric_changes"],
                    f"Unexpected MAX_ABS replay change: {path}")
    require(seen == expected, "v2.1 replay evidence is incomplete")


def audit_footprint_corrections(root):
    """Check the footprint correction record against the sealed receipts it corrects.

    The sealed receipts keep the published undercount, so the record is the only place the
    corrected sizes exist. Verify it still describes those exact receipts, that it claims no
    scoring change, and that every correction is the omitted array and nothing else.
    """
    record = read_json(root / FOOTPRINT_CORRECTIONS)
    require(record["replays"], "Empty footprint correction record")
    seen = set()
    for entry in record["replays"]:
        track, path = entry["track"], root / entry["frozen_receipt"]
        require(track == "emeraldbay-chem" and entry["split"] == "sealed"
                and path.parent == root / "tracks" / track / "receipts"
                and entry["entrant"] not in seen,
                f"Unexpected footprint correction source: {path}")
        seen.add(entry["entrant"])
        verify_hash(path, entry["frozen_receipt_sha256"])
        frozen = read_json(path)
        before, after = entry["footprint_before"], entry["footprint_after"]
        require(entry["entrant"] == frozen["entrant"] and entry["split"] == frozen["split"]
                and before == frozen["footprint"],
                f"Footprint correction does not match its receipt: {path}")
        # A footprint-only correction must leave every scored quantity untouched.
        require(entry["score_before"] == entry["score_after"] == published_score(track, frozen)
                and not entry["metric_changes"]
                and entry["prediction_hashes_before"] == frozen["receipt_hashes"]["predictions_sha256"]
                and entry["prediction_hashes_after"] == entry["prediction_hashes_before"],
                f"Footprint correction changes a scored value: {path}")
        omitted = entry["omitted_values"]
        require(type(omitted) is int and omitted > 0
                and after["n_params"] - before["n_params"] == omitted
                and after["raw_bytes"] - before["raw_bytes"] == omitted * 4
                and after["gzip_bytes"] > before["gzip_bytes"]
                and after["measurement_scope"] == before["measurement_scope"],
                f"Footprint correction size does not match the omitted array: {path}")
        verify_measurements({key: after[key] for key in ("n_params", "raw_bytes", "gzip_bytes")})
        require(entry["entrant_code_sha256_before"] != entry["entrant_code_sha256_after"]
                and entry["entrant_code_sha256_before"] == frozen["receipt_hashes"]["code_sha256"],
                f"Footprint correction code identity mismatch: {path}")


def audit(root=ROOT, *, assets=None):
    audit_data(root)
    audit_splits(root)
    audit_locks(root)
    audit_receipts(root)
    audit_replays(root)
    audit_footprint_corrections(root)
    legacy_events(root)
    submissions = root / "submissions"
    example_dirs = sorted((submissions / "examples").iterdir())
    require(example_dirs, "No worked examples")
    results = {}
    for example in example_dirs:
        require(example.is_dir() and not is_link(example), f"Unexpected examples entry: {example}")
        results[example.relative_to(root).as_posix()] = validate(example, root=root, assets=assets)
    for manifest in sorted(submissions.rglob("submission.json")):
        if manifest.parent == submissions / "template":
            for path in manifest.parent.iterdir():
                require(path.is_file() and not is_link(path), f"Invalid legacy template file: {path}")
                check_restricted(path.read_text(encoding="utf-8"), path)
        elif manifest.parent not in example_dirs:
            results[manifest.parent.relative_to(root).as_posix()] = validate(
                manifest.parent, root=root, assets=assets, smoke=False
            )
    return results


def log_label(directory):
    """Escape a folder name for one visible log line.

    Non-printable characters use Python escapes. The GitHub Actions runner treats "##[" anywhere in a line,
    and "::" at the start of a line, as workflow commands, so those sequences gain a backslash. Other
    characters, including a single "#", print unchanged.
    """
    label = "".join(char if char.isprintable() else repr(char)[1:-1] for char in directory)
    label = label.replace("##[", "##\\[")
    return "\\" + label if label.lstrip().startswith("::") else label


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assets", type=Path, help="local directory for mechanical external asset checks")
    args = parser.parse_args()
    try:
        results = audit(assets=args.assets)
    except (ValueError, KeyError, OSError, SyntaxError, subprocess.SubprocessError) as exc:
        print(f"Benchmark audit failed: {exc}", file=sys.stderr)
        return 1
    for directory, result in results.items():
        print(f"{log_label(directory)} {json.dumps(result)}")
    print("Benchmark mechanical audit passed. Historical exceptions are documented in BENCHMARK_SPEC.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
