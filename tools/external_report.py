"""Summarize preregistered errors and historical rows without re-scoring labels."""

import argparse
from itertools import combinations
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import kendalltau

from opal_bench.data import ROOT
from opal_bench.external.score import BUDGETS, DEV_EXCLUSIONS, LEGACY_HEADS, METHODS, OPAL, RULES, SHIPPED, digest, load_json
from opal_bench.leaderboard import RETIRED_OPAL_METHODS

ROOT = Path(ROOT)
PREVIOUS_OPAL_LABEL = "Opal v1"


def summarize(rows):
    key = ["lab", "unit", "draw"]
    if rows.duplicated([*key, "model"]).any() or not (rows[["mse", "mid"]] > 0).all().all():
        raise ValueError("Expected unique rows and positive errors")
    # A method can enter only on the cohort and draws defined by the MID anchor.
    expected = rows.loc[rows.model.eq("MID"), key].sort_values(key).reset_index(drop=True)
    complete = []
    for name, method in rows.groupby("model"):
        if method[key].sort_values(key).reset_index(drop=True).equals(expected):
            complete.append(name)
    data = rows[rows.model.isin(complete)].copy()
    data["log_ratio"] = np.log(data.mse / data.mid)
    units = data.groupby(["lab", "unit", "model"]).log_ratio.mean().unstack("model")
    if units.empty:
        raise ValueError("No complete methods")
    names = list(units.columns)
    values = [group.to_numpy() for _, group in units.groupby(level="lab")]
    labs = np.asarray([v.mean(axis=0) for v in values])
    center = labs.mean(axis=0)
    order = np.argsort(center, kind="stable")
    resamples = np.zeros((2000, len(names)))
    rng = np.random.default_rng(0)
    chosen = rng.integers(len(labs), size=(2000, len(labs)))
    for j in range(len(labs)):
        for idx, lab in enumerate(values):
            mask = chosen[:, j] == idx
            resamples[mask] += lab[rng.integers(len(lab), size=(mask.sum(), len(lab)))].mean(axis=1)
    ci = np.exp(np.quantile(resamples / len(labs), (0.025, 0.975), axis=0))

    n = len(labs)
    if n <= 17:
        # A two-sided test gives opposite patterns the same absolute statistic.
        # Fix the last sign and enumerate one pattern from each opposite pair.
        numbers = np.arange(2 ** (n - 1), dtype=np.uint32)[:, None]
        signs = 1 - 2 * ((numbers >> np.arange(n)) & 1).astype(float)
    else:
        signs = np.r_[np.ones((1, n)), 2 * rng.integers(2, size=(19999, n)) - 1]
    comparisons = []
    for a, b in combinations(range(len(names)), 2):
        differences = labs[:, a] - labs[:, b]
        null = np.abs(signs @ differences)
        p = float((null + 1e-13 >= abs(differences.sum())).mean())
        comparisons.append((p, names[a], names[b]))
    corrected = {}
    previous = 0.0
    for i, (p, a, b) in enumerate(sorted(comparisons)):
        previous = min(1.0, max(previous, p * (len(comparisons) - i)))
        corrected[(a, b)] = previous

    output = []
    for i in order:
        leader = names[order[0]]
        comparison = corrected.get(tuple(sorted((leader, names[i]))))
        output.append(dict(model=names[i], ratio=float(np.exp(center[i])),
                           interval=ci[:, i].tolist() if len(units) > 1 else None,
                           rank=1 + int((center < center[i]).sum()),
                           tied_with_leader=comparison is not None and comparison >= 0.05))
    return {"labs": n, "units": len(units), "scores": output,
            "omitted_incomplete": sorted(set(rows.model) - set(complete)),
            "comparisons": [{"a": a, "b": b, "p_holm": p} for (a, b), p in corrected.items()]}


def historical():
    rows = pd.read_csv(ROOT / "leaderboard" / "rows.csv.gz")
    rows = rows[~rows.model.isin(RETIRED_OPAL_METHODS)]
    match = ["split", "lab", "unit", "k", "draw"]
    mid = rows[rows.model.eq("MID")][match + ["mse"]].rename(columns={"mse": "mid"})
    return rows.merge(mid, on=match, validate="many_to_one")


def load_runs(directory, splits):
    tables, footprint, receipts = [], {}, {}
    for filename in sorted(directory.glob("*.report.*.json")):
        split = filename.name.split(".", 1)[0]
        if split not in splits or filename.name.endswith(".inputs.json"):
            continue
        receipt = filename.with_suffix(".inputs.json")
        if not receipt.is_file():
            continue
        report = json.loads(filename.read_text(encoding="utf-8"))
        table = pd.DataFrame(report["rows"])
        stored_name = table.model.iat[0]
        name = OPAL if stored_name == PREVIOUS_OPAL_LABEL else stored_name
        if name in receipts.get(split, {}) or set(table.split) != {split} or set(table.model) != {stored_name}:
            raise ValueError(f"Duplicate or mismatched report rows in {filename.name}")
        table["model"] = name
        receipts.setdefault(split, {})[name] = json.loads(receipt.read_text(encoding="utf-8"))
        adjusted = table[table.k.gt(0) & ~table.model.eq("FS_LIN5_lam")].copy()
        adjusted["model"] += " + k-shot"
        # MID on each draw must be the fixed rule and the paired denominator.
        keep = table.model.ne("FS_LIN5_lam")
        table.loc[keep, "mse"] = table.loc[keep, "frozen_mse"]
        tables.extend((table[~(table.model.eq("FS_LIN5_lam") & table.k.eq(0))], adjusted))
        path = directory / f"{split}.{stored_name}.footprint.json"
        if path.exists():
            footprint[(split, name)] = json.loads(path.read_text(encoding="utf-8"))
    for split, methods in receipts.items():
        fingerprints = list(methods.values())
        first = fingerprints[0]
        if any(any(item[key] != first[key] for key in ("protocol", "files")) for item in fingerprints[1:]):
            raise ValueError(f"The {split} report contains different cohorts or protocols")
    return pd.concat(tables) if tables else pd.DataFrame(), footprint, receipts


def locked_status(directory):
    status = {}
    for split in ("test", "fresh"):
        attempt = directory / f"{split}.locked-attempt.json"
        complete = directory / f"{split}.locked-complete.json"
        if complete.is_file() and not attempt.is_file():
            raise ValueError(f"The {split} completion receipt has no recorded attempt")
        status[split] = {"attempt": load_json(attempt) if attempt.is_file() else None,
                         "completion": load_json(complete) if complete.is_file() else None}
    return status


def model_status(models, pilot, registered, locks, pilot_failures, registered_failures):
    status = {}
    for name in models:
        row = {}
        for label, split, tables, failures in (
            ("pilot", "dev", pilot, pilot_failures), ("dev", "dev", registered, registered_failures),
            ("test", "test", registered, registered_failures), ("fresh", "fresh", registered, registered_failures),
        ):
            required = {k: {name} for k in BUDGETS}
            if name == "FS_LIN5_lam":
                del required[0]
            else:
                for k in BUDGETS[1:]:
                    required[k].add(f"{name} + k-shot")
            covered = {k: variants & {entry["model"] for entry in tables.get(f"{split}/{k}", {}).get("scores", [])}
                       for k, variants in required.items()}
            failure = failures.get((split, name), [])
            lock = locks.get(split, {})
            if covered == required:
                row[label] = "Scored"
            elif any(covered.values()):
                row[label] = "Incomplete score coverage"
            elif failure:
                row[label] = failure[-1]["reason"]
            elif lock.get("completion") and name in lock["completion"]["failed"]:
                row[label] = "Scoring failed"
            elif lock.get("attempt") and not lock.get("completion"):
                row[label] = "Attempt incomplete"
            elif lock.get("completion"):
                row[label] = "No comparable score"
            else:
                row[label] = "Pending"
        status[name] = row
    return status


def model_variant(name):
    method = name.removesuffix(" + k-shot")
    return method, "k-shot" if method != name or method == "FS_LIN5_lam" else "frozen"


def describe(report, show_variants):
    variant_column = " Variant |" if show_variants else ""
    variant_rule = " --- |" if show_variants else ""
    lines = [f"{report['labs']} labs, {report['units']} units.", "",
             f"| Method |{variant_column} Point rank | MSE / MID [95% CI] | vs point leader |",
             f"| --- |{variant_rule} ---: | ---: | --- |"]
    for row in report["scores"]:
        ci = row["interval"]
        interval = f" [{ci[0]:.3f}, {ci[1]:.3f}]" if ci else " [unavailable]"
        tag = "indistinguishable" if row["tied_with_leader"] else ""
        method, treatment = model_variant(row["model"])
        variant = f" {treatment} |" if show_variants else ""
        lines.append(f"| {method} |{variant} {row['rank']} | {row['ratio']:.3f}{interval} | {tag} |")
    lines.append("")
    if report["omitted_incomplete"]:
        lines.extend(["Incomplete coverage. " + ", ".join(report["omitted_incomplete"]) + ".", ""])
    return lines


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, required=True, help="Shipped development pilot checkpoints")
    parser.add_argument("--registered-runs", type=Path, help="Clean development and locked checkpoints")
    parser.add_argument("--out", type=Path, help="Write a standalone comparison report")
    parser.add_argument("--json", type=Path, required=True)
    parser.add_argument("--hardware", help="Verified CPU model for this run")
    parser.add_argument("--leaderboard", type=Path, help="Replace the marked comparison section in the main leaderboard")
    args = parser.parse_args(argv)
    if args.out is None and args.leaderboard is None:
        parser.error("Pass --leaderboard or --out for the Markdown report")
    frontier = "scBIG-module-ridge"
    models = (*RULES, *METHODS, *LEGACY_HEADS, OPAL)
    pilot_rows, footprints, receipts = load_runs(args.runs, {"dev"})
    registered_dir = args.registered_runs or args.runs
    if args.registered_runs and args.registered_runs.resolve() == args.runs.resolve():
        parser.error("Pass separate directories for the shipped pilot and registered runs")
    locks = locked_status(registered_dir)
    complete_splits = {split for split, entry in locks.items() if entry["completion"] is not None}
    registered_splits = complete_splits | ({"dev"} if args.registered_runs else set())
    registered_rows, registered_footprints, registered_receipts = load_runs(registered_dir, registered_splits)
    pilot_hash = digest(SHIPPED / "bench_pairs.csv.gz")
    if any(item["files"]["bench_pairs.csv.gz"] != pilot_hash for item in receipts.get("dev", {}).values()):
        parser.error("--runs must contain the shipped development pilot. Use --registered-runs for the rebuilt cohort.")
    training_hashes = {item["files"]["bench_pairs.csv.gz"] for methods in registered_receipts.values()
                       for item in methods.values()}
    if pilot_hash in training_hashes or len(training_hashes) > 1:
        parser.error("Registered results must share the independently normalized development input")
    for split in complete_splits:
        attempt, completion = locks[split]["attempt"], locks[split]["completion"]
        scored, failed = set(completion["completed"]), set(completion["failed"])
        if (scored & failed or scored | failed != set(attempt["methods"]) or set(attempt["methods"]) != set(models)
                or scored != set(registered_receipts.get(split, {}))):
            parser.error(f"The {split} results disagree with the locked attempt receipts")
    footprint = {name: f for (split, name), f in footprints.items() if split == "dev"}
    registered_dev = {name: f for (split, name), f in registered_footprints.items() if split == "dev"}
    pilot_failures, registered_failures = {}, {}
    for directory, failures, splits in ((args.runs, pilot_failures, {"dev"}),
                                        (registered_dir, registered_failures, registered_splits | {"test", "fresh"})):
        for path in sorted(directory.glob("*.failure.json")):
            failure = load_json(path)
            if failure["split"] in splits:
                failures.setdefault((failure["split"], failure["model"]), []).append(failure)
    old_rows = historical()
    if not registered_rows.empty and "dev" in set(registered_rows.split):
        expected_dev = set(old_rows.loc[old_rows.split.eq("dev"), "lab"]) - DEV_EXCLUSIONS
        for _, rows in registered_rows.loc[registered_rows.split.eq("dev")].groupby("model"):
            if set(rows.lab) != expected_dev:
                parser.error("Registered development results must cover the amended development roster")
    results = {}
    for label, table in (("pilot", pilot_rows), ("registered", registered_rows), ("historical", old_rows)):
        results[label] = {}
        if not table.empty:
            for (track, k), group in table.groupby(["split", "k"]):
                if group.model.eq("MID").any():
                    results[label][f"{track}/{k}"] = summarize(group)
    statuses = model_status(models, results["pilot"], results["registered"], locks,
                            pilot_failures, registered_failures)
    agreement = []
    for cohort, tables in results.items():
        for a, b in combinations(tables, 2):
            if a.split("/")[1] != b.split("/")[1]:
                continue
            x = pd.DataFrame(tables[a]["scores"]).set_index("model").ratio
            y = pd.DataFrame(tables[b]["scores"]).set_index("model").ratio
            common = pd.concat([x, y], axis=1).dropna()
            tau = float(kendalltau(*common.to_numpy().T).statistic) if len(common) >= 2 else float("nan")
            agreement.append(dict(cohort=cohort, a=a, b=b, methods=len(common), tau=tau if np.isfinite(tau) else None))

    text = [
        "# External model comparison", "",
        f"**Conflict of interest.** The Tiny Intelligence Lab developed Opal-Bench and {OPAL}. The team had seen "
        "every public track before this round. Outside entrants may have had less access.", "",
        "The shipped development pilot and the archived results use their historical inputs. Registered results "
        "require the rebuilt development cohort and a completed attempt receipt for each holdout.", "",
        *(line
          for split, record in locks.items()
          if record["attempt"] and record["attempt"].get("review_mode") == "sole-researcher-retrospective"
          for line in (f"The sole researcher {'completed' if record['completion'] else 'started'} the {split} holdout "
                       "attempt under the retrospective protocol. "
                       "Independent validation was unavailable.", "")),
        "The [machine-readable report](external-results.json) contains full-precision estimates, method input "
        "receipts and the Holm-adjusted p-value for every evaluated method pair.", "",
        "On the pilot, `FS_LIN5_lam` is the original few-shot fit, and the k-shot MID row uses the common "
        "MID-anchored ridge correction.", "",
        "Point ranks describe the score order. “Indistinguishable” means the Holm-adjusted paired lab test did "
        "not separate a method from the point leader. A singleton cohort has no sampling interval.", "",
        "Reporting amendment, 2026-11-29. The 17-lab development comparison now uses exact two-sided sign flips. "
        "The prior 20,000-pattern calculation could not resolve a Holm-adjusted p-value below 0.05 across 1,081 comparisons. "
        "The updated report uses the original saved errors, with the original effect estimates and bootstrap intervals.", "",
        "## Run status by model", "",
        "The registered comparison uses 17 rebuilt development labs. ABBVIE25 was excluded because its original "
        "construct counts could not be verified. [Archived amendments](external-receipts.zip)", "",
        "| Model | Shipped pilot | Clean development | Locked test | SHEN26 |",
        "| --- | --- | --- | --- | --- |",
        *(f"| {name} | {row['pilot']} | {row['dev']} | {row['test']} | {row['fresh']} |" for name, row in statuses.items()),
        "", "## External roster and development footprint", "",
        "Footprints use one CPU thread. The published byte count covers the embedding or pretrained files used "
        "by the scorer. Training CPU time sums the development-fold fits. Inference timing includes target calibration.", "",
        f"GenePert and {OPAL} cache frozen predictions during the repeated-draw report. GenePert's uncached "
        "development-trial times are in the machine-readable report.", "",
        "| Model | Status | Fitted + target params | Embedding MiB | Peak MiB | Train CPU s | CPU s / 1k | Hardware |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    for name in models:
        if name in registered_dev or name in footprint:
            f = registered_dev[name] if name in registered_dev else footprint[name]
            label = "Registered development" if name in registered_dev else "Pilot scored"
            text.append(f"| {name} | {label} | {f['params']} + {f['calibration_params']} | "
                        f"{f['embedding_input_bytes'] / 2**20:.2f} | {f['peak_ram_mib']:.2f} | "
                        f"{f['training_cpu_s']:.3f} | {f['inference_cpu_s_per_1000']:.5f} | {args.hardware or f['cpu']} |")
        else:
            failed = pilot_failures.get(("dev", name), [])
            status = failed[-1]["reason"] if failed else "No completed pilot checkpoint"
            text.append(f"| {name} | {status} | — | — | — | — | — | — |")
    text.extend(["", f"{frontier} transfers the module representation into a scalar readout. See the model card for the adaptation.", ""])
    titles = (("registered", "Registered development and holdout evaluation"), ("pilot", "Shipped development pilot"),
              ("historical", "Published historical rows"))
    for label, title in titles:
        if not results[label]:
            continue
        text.extend([f"## {title}", ""])
        for track in ("dev", "test", "fresh"):
            for k in BUDGETS:
                report = results[label].get(f"{track}/{k}")
                if report is not None:
                    text.extend([f"### {track}, k = {k}" + (" (zero-shot)" if k == 0 else ""), "",
                                 *describe(report, show_variants=label != "historical" and k > 0)])
    text.extend(["## Rank agreement across tracks", "", "| Cohort | Track and k | Track and k | Common methods | Kendall τ-b |",
                 "| --- | --- | --- | ---: | ---: |"])
    for row in agreement:
        value = f"{row['tau']:.3f}" if row["tau"] is not None else "unavailable"
        text.append(f"| {row['cohort']} | {row['a']} | {row['b']} | {row['methods']} | {value} |")
    if args.out:
        args.out.write_text("\n".join(text) + "\n", encoding="utf-8")
    if args.leaderboard:
        begin = "<!-- begin generated external comparison -->"
        end = "<!-- end generated external comparison -->"
        existing = args.leaderboard.read_text(encoding="utf-8")
        prefix, opening, body = existing.partition(begin)
        _, closing, suffix = body.partition(end)
        if not opening or not closing:
            raise ValueError("The main leaderboard must have external comparison markers")
        section = "\n".join(["## External model comparison", *text[1:]]).rstrip()
        args.leaderboard.write_text(f"{prefix}{begin}\n\n{section}\n\n{end}{suffix}", encoding="utf-8", newline="\n")
    by_track = {split: {name: f for (track, name), f in (footprints if split == "dev" else registered_footprints).items()
                       if track == split}
                for split in ("dev", "test", "fresh")}
    selections, trial_profiles = {}, {}
    selection_dirs = {"pilot": args.runs}
    if args.registered_runs:
        selection_dirs["registered"] = registered_dir
    for cohort, directory in selection_dirs.items():
        selections[cohort], trial_profiles[cohort] = {}, {}
        for name in models:
            selection = directory / f"{name}.selection.json"
            if name == OPAL and not selection.is_file():
                selection = directory / f"{PREVIOUS_OPAL_LABEL}.selection.json"
            if selection.is_file():
                selections[cohort][name] = load_json(selection)
            for trial in sorted(directory.glob(f"dev.{name}.select.[0-2].json")):
                trial_profiles[cohort].setdefault(name, {})[trial.stem.rsplit(".", 1)[1]] = load_json(trial)["footprint"]
    for cohort in ("pilot", "registered"):
        for table in results[cohort].values():
            for row in table["scores"]:
                row["model"], row["variant"] = model_variant(row["model"])
            for pair in table["comparisons"]:
                pair["a"], pair["a_variant"] = model_variant(pair["a"])
                pair["b"], pair["b_variant"] = model_variant(pair["b"])
    args.json.write_text(json.dumps({**results, "agreement": agreement, "footprint": by_track,
                                    "hardware": args.hardware, "selections": selections["pilot"],
                                    "trial_profiles": trial_profiles["pilot"],
                                    "registered_selections": selections.get("registered", {}),
                                    "registered_trial_profiles": trial_profiles.get("registered", {}),
                                    "report_inputs": receipts, "registered_report_inputs": registered_receipts,
                                    "registered_footprints": {split: {name: f for (track, name), f in registered_footprints.items()
                                                                     if track == split} for split in ("dev", "test", "fresh")},
                                    "model_status": statuses, "locked_attempts": locks,
                                    "failures": [failure for entries in (pilot_failures, registered_failures)
                                                 for group in entries.values() for failure in group]}, indent=2,
                                    allow_nan=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
