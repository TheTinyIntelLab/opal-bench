"""Summarize preregistered errors and historical rows without re-scoring labels."""

import argparse
import hashlib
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
TRACK_NAMES = {"dev": "Development", "test": "Locked test", "fresh": "Retrospective SHEN26"}
OPAL_NOTE = (
    "*Opal-v1-API-K562 uses MID for its frozen prediction wherever the API abstains. "
    "In the shipped coverage check the API returned estimates for 849 of 213,776 non-source development rows. "
    "It abstained on every SHEN26 pair. At positive k the shared calibration can adjust the MID fallback.*"
)


def displayed_ranks(values, *, descending=False):
    displayed = [f"{value:.3f}" for value in values]
    ranks = {}
    for rank, value in enumerate(sorted(displayed, key=float, reverse=descending), start=1):
        ranks.setdefault(value, rank)
    return [ranks[value] for value in displayed]


def summarize(rows, *, anchor="MID"):
    key = ["lab", "unit", "draw"]
    if rows.duplicated([*key, "model"]).any() or not (rows[["mse", "mid"]] > 0).all().all():
        raise ValueError("Expected unique rows and positive errors")
    # A method can enter only on the cohort and draws defined by the MID anchor.
    expected = rows.loc[rows.model.eq(anchor), key].sort_values(key).reset_index(drop=True)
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
    ratios = np.exp(center)
    ranks = displayed_ranks(ratios)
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
        output.append(dict(model=names[i], ratio=float(ratios[i]),
                           interval=ci[:, i].tolist() if len(units) > 1 else None,
                           rank=ranks[i],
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


def load_runs(directory, splits, methods=None):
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
        if methods is not None and name not in methods:
            continue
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


def attach_cellgemma(directory, reference, reference_receipts):
    from opal_bench.external.cellgemma import registration
    from opal_bench.external.score import CELLGEMMA

    selected = load_json(directory / "selection.json")
    winner, route_a = selected["registered"], selected["route_a"]
    if winner not in CELLGEMMA or route_a not in CELLGEMMA[:2] or winner not in {route_a, CELLGEMMA[2]}:
        raise ValueError("Invalid CellGemma selection")
    finalists = {route_a, CELLGEMMA[2]}
    choices = {method: load_json(directory / f"{method}.selection.json") for method in CELLGEMMA}
    metrics = {}
    for method, choice in choices.items():
        trials = choice["grid_log_ratios"]
        if len(trials) != 3 or not np.isfinite(trials).all() or choice["winner"] != int(np.argmin(trials)):
            raise ValueError(f"Invalid CellGemma development trials for {method}")
        metrics[method] = trials[choice["winner"]]
    if min(CELLGEMMA[:2], key=metrics.__getitem__) != route_a or min((route_a, CELLGEMMA[2]), key=metrics.__getitem__) != winner:
        raise ValueError("CellGemma selection disagrees with the registered development rule")
    locks = locked_status(directory)
    for split, record in locks.items():
        attempt, completion = record["attempt"], record["completion"]
        expected_configs = {method: choices[method]["winner"] for method in finalists}
        if not attempt or not completion or attempt["methods"] != expected_configs or set(completion["completed"]) != finalists:
            raise ValueError(f"CellGemma has no complete single scoring attempt for {split}")
    rows, footprints, receipts = load_runs(directory, set(TRACK_NAMES), finalists)
    registration_sha256 = registration()["sha256"]
    for split in TRACK_NAMES:
        baseline = reference_receipts[split]["MID"]
        actual = receipts.get(split, {})
        if set(actual) != finalists or any(
            entry["cellgemma_registration"] != registration_sha256
            or any(entry[key] != baseline[key] for key in ("protocol", "files"))
            for entry in actual.values()
        ):
            raise ValueError(f"CellGemma's {split} results differ from the archived cohort or registration")
        for method, current in actual.items():
            prior = choices[method]["inputs"]
            config = choices[method]["winner"]
            if (not (directory / f"{split}.{method}.report.{config}.json").is_file()
                    or any(prior[key] != current[key]
                           for key in ("cellgemma_registration", "code", "assets", "inference_receipt_sha256"))):
                raise ValueError(f"CellGemma's {split} configuration changed after development")

    keys = ["split", "lab", "unit", "k", "draw"]
    anchor = reference.loc[reference.model.eq("MID"), [*keys, "mid"]].sort_values(keys).reset_index(drop=True)
    for method in finalists:
        frozen = rows.loc[rows.model.eq(method), [*keys, "mid"]].sort_values(keys).reset_index(drop=True)
        if not anchor[keys].equals(frozen[keys]) or not np.allclose(anchor.mid, frozen.mid, atol=0, rtol=1e-12):
            raise ValueError(f"{method} results disagree with the registered MID draws")
    winner_rows = rows.loc[rows.model.isin([winner, f"{winner} + k-shot"])]
    strata = pd.DataFrame(load_json(directory / "variance-strata.json"))
    if not all((track, winner) in footprints for track in TRACK_NAMES):
        raise ValueError("CellGemma's winning route is missing a footprint")
    return winner, winner_rows, footprints, receipts, locks, strata


FRONTIER_KEY = "frontier_post_hoc_round"
FRONTIER_FIELDS = ["split", "unit", "lab", "k", "draw", "model", "mse", "frozen_mse", "mid"]


def frontier_registration():
    receipt = load_json(ROOT / "PREREG_EXTERNAL.sha256.json")[FRONTIER_KEY]
    canonical = json.dumps(receipt["protocol"], sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()
    if hashlib.sha256(canonical).hexdigest() != receipt["sha256"]:
        raise ValueError("Post-hoc frontier registration hash mismatch")
    return receipt


def attach_frontier(directory, reference):
    """Load the post-hoc frontier receipts and require them to share the registered MID anchor."""
    receipt = frontier_registration()
    protocol = receipt["protocol"]
    found = {path.name: digest(path) for path in sorted(directory.glob("*.json"))}
    if found != protocol["files_sha256"]:
        raise ValueError("The frontier receipts do not match their registration")
    mid = reference.loc[reference.model.eq("MID")].set_index(["split", "unit", "k", "draw"]).mid.sort_index()
    tables, footprints, selections, trials = [], {}, {}, {}
    for name, entry in protocol["models"].items():
        label, config = entry["report_name"], entry["selected_config"]
        if "grid_log_ratios" in entry:
            grid = entry["grid_log_ratios"]
            if int(min(grid, key=grid.get)) != config:
                raise ValueError(f"{name} did not use its development-selected configuration")
            selections[name] = {"winner": config, "grid_log_ratios": grid}
            for trial in "012":
                trials.setdefault(name, {})[trial] = load_json(directory / f"dev.{label}.select.{trial}.json")["footprint"]
        for split in ("dev", "test", "fresh"):
            report = load_json(directory / f"{split}.{label}.report.{config}.json")
            table = pd.DataFrame(report["rows"])
            if (list(table.columns) != FRONTIER_FIELDS or set(table.split) != {split} or set(table.model) != {label}
                    or table.duplicated(["unit", "k", "draw"]).any()):
                raise ValueError(f"Unexpected frontier rows for {name} on {split}")
            observed = table.set_index(["split", "unit", "k", "draw"]).mid.sort_index()
            anchor = mid.loc[[split]]
            if not observed.index.equals(anchor.index) or not np.allclose(observed, anchor, rtol=1e-12, atol=0):
                raise ValueError(f"{name} does not share the registered MID anchor on {split}")
            if not table.loc[table.k.eq(0), "mse"].equals(table.loc[table.k.eq(0), "frozen_mse"]):
                raise ValueError(f"{name} zero-shot rows must equal the frozen prediction")
            table["model"] = name
            tables.append(table)
            footprints[split, name] = report["footprint"]
    return dict(rows=pd.concat(tables, ignore_index=True), footprints=footprints, selections=selections,
                trials=trials, registration=receipt)


def frontier_mark(name):
    return "\u2020"


def cellgemma_breakdowns(rows, tables, winner, strata, technologies):
    data = rows.merge(strata, on=["split", "unit"], how="left", validate="many_to_one")
    data["technology"] = data.lab.map(technologies)
    if data[["technology", "variance_stratum"]].isna().any().any():
        raise ValueError("CellGemma reporting strata do not cover the registered cohort")
    breakdowns = {}
    for field in ("technology", "variance_stratum"):
        breakdowns[field] = [
            {"track": track, "k": int(k), "group": label, **summarize(group)}
            for (track, k, label), group in data.groupby(["split", "k", field])
        ]
    calibrated = f"{winner} + k-shot"
    variants = {key: {row["model"]: row["ratio"] for row in table["scores"] if row["model"] in {winner, calibrated}}
                for key, table in tables.items()}
    breakdowns["adaptation"] = [
        {"track": track, "k": k, "zero_shot": variants[f"{track}/0"][winner],
         "frozen_same_draws": variants[f"{track}/{k}"][winner],
         "adapted": variants[f"{track}/{k}"].get(calibrated)}
        for track in TRACK_NAMES for k in BUDGETS
    ]
    return breakdowns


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


def overall_scores(tables, methods):
    """Score complete k-shot methods on both registered holdouts."""
    tracks = ("test", "fresh")
    budgets = [k for k in BUDGETS if k > 0]
    cells = {}
    for track in tracks:
        for k in budgets:
            table = tables.get(f"{track}/{k}")
            if table is None:
                continue
            cells[(track, k)] = {method: row["ratio"] for row in table["scores"]
                                 for method, variant in [model_variant(row["model"])]
                                 if variant == "k-shot"}
    expected = [(track, k) for track in tracks for k in budgets]
    ranked, incomplete = [], {}
    for method in methods:
        missing = [f"{track}/{k}" for track, k in expected if method not in cells.get((track, k), {})]
        if missing:
            incomplete[method] = missing
            continue
        ratios = {track: [cells[(track, k)][method] for k in budgets] for track in tracks}
        track_means = {track: float(np.exp(np.mean(np.log(values)))) for track, values in ratios.items()}
        points = float(100 / np.exp(np.mean(np.log(list(track_means.values())))))
        ranked.append({"model": method, "score": points, "track_ratios": track_means,
                       "ratios_by_budget": {track: dict(zip(budgets, values)) for track, values in ratios.items()}})
    ranked.sort(key=lambda row: (-row["score"], row["model"]))
    for row, rank in zip(ranked, displayed_ranks([row["score"] for row in ranked], descending=True)):
        row["rank"] = rank
    return {"tracks": list(tracks), "budgets": budgets, "scores": ranked, "unranked": incomplete}


def describe(report, show_variants, footprints=None, track=None):
    variant_column = " Variant |" if show_variants else ""
    variant_rule = " --- |" if show_variants else ""
    resource_columns = " Peak RAM MiB | CPU s |" if footprints is not None else ""
    resource_rule = " ---: | ---: |" if footprints is not None else ""
    lines = [f"{report['labs']} labs, {report['units']} units.", "",
             f"| Method |{variant_column} Point rank | MSE / MID [95% CI] | vs point leader |{resource_columns}",
             f"| --- |{variant_rule} ---: | ---: | --- |{resource_rule}"]
    leader = report["scores"][0]["model"]
    comparisons = {frozenset((entry["a"], entry["b"])): entry["p_holm"] for entry in report["comparisons"]}
    for row in report["scores"]:
        ci = row["interval"]
        interval = f" [{ci[0]:.3f}, {ci[1]:.3f}]" if ci else " [unavailable]"
        tag = "indistinguishable" if row["tied_with_leader"] else ""
        method, treatment = model_variant(row["model"])
        variant = f" {treatment} |" if show_variants else ""
        resources = ""
        if footprints is not None:
            profile = footprints.get(f"{track}/{method}")
            resources = (f" {profile['peak_ram_mib']:.2f} | {profile['cpu_s']:.2f} |" if profile else " — | — |")
            adjusted_p = comparisons.get(frozenset((leader, row["model"])))
            if adjusted_p is not None:
                tag = f"Holm p = {adjusted_p:.6g}"
        lines.append(f"| {method} |{variant} {row['rank']} | {row['ratio']:.3f}{interval} | {tag} |{resources}")
    lines.append("")
    if report["omitted_incomplete"]:
        lines.extend(["Incomplete coverage. " + ", ".join(report["omitted_incomplete"]) + ".", ""])
    return lines


def noise_note(estimate):
    if estimate is None:
        return "Noise ceiling (replicate MSE / MID). Unavailable for this aggregation."
    if estimate["covered_units"] == 0:
        return "Noise ceiling (replicate MSE / MID). No matched replicate units."
    return (f"Noise ceiling (replicate MSE / MID, k = 0). {estimate['covered_ratio_vs_mid']:.3f} "
            f"over {estimate['covered_units']} of {estimate['units']} units.")


def lab_scores(rows):
    rows = rows.assign(log_ratio=np.log(rows.mse / rows.mid))
    ratios = np.exp(rows.groupby(["unit", "model", "k"]).log_ratio.mean()
                    .groupby(["model", "k"]).mean().unstack("k"))
    ranks = {}
    for k, values in ratios.items():
        scored = values.dropna()
        ranks[k] = dict(zip(scored.index, displayed_ranks(scored)))
    output = []
    for name, row in ratios.iterrows():
        model, variant = model_variant(name)
        output.append({"model": model, "variant": variant,
                       "scores": {str(k): {"ratio": float(ratio), "rank": ranks[k][name]}
                                  for k, ratio in row.dropna().items()}})
    return output


def describe_lab(scores):
    lines = ["| Method | Variant | " + " | ".join(f"k = {k}" for k in BUDGETS) + " |",
             "| --- | --- |" + " ---: |" * len(BUDGETS)]
    for row in scores:
        cells = []
        for k in BUDGETS:
            entry = row["scores"].get(str(k))
            cells.append(f"{entry['ratio']:.3f} (#{entry['rank']})" if entry else "—")
        lines.append(f"| {row['model']} | {row['variant']} | " + " | ".join(cells) + " |")
    return [*lines, "", OPAL_NOTE, ""]


def restricted_reports(rows, audit):
    reports = {}
    for lab, track in (("DU17", "dev"), ("HAN17", "test"), ("KLINGBEIL24", "test"),
                       ("SCHEMATIC25", "test")):
        table = rows.loc[rows.lab.eq(lab) & rows.split.eq(track)]
        if table.empty:
            continue
        baseline = table.loc[table.model.eq("MID") & table.k.eq(0), ["unit", "mid"]]
        if track == "dev":
            units = audit["replicate_rebuilds"][f"{lab}.audit"]["units"]
            # DU17's lab mean is its single cell line.
            ratios = [next(iter(units.values()))["noise_mse"] / baseline.mid.iat[0]]
        else:
            by_unit = audit["registered_noise_vs_mid"]["test"]["by_unit"]
            ratios = [by_unit[unit] for unit in baseline.unit if unit in by_unit]
        reports[lab] = {"track": track, "noise": {"units": len(baseline), "covered_units": len(ratios),
                        "covered_ratio_vs_mid": float(np.exp(np.log(ratios).mean())) if ratios else None},
                        "scores": lab_scores(table)}
    return reports


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, required=True, help="Shipped development pilot checkpoints")
    parser.add_argument("--registered-runs", type=Path, help="Clean development and locked checkpoints")
    parser.add_argument("--cellgemma-runs", type=Path, help="Completed separate CellGemma scoring round")
    parser.add_argument("--burgold-replay", type=Path, help="Checksummed corrected BURGOLD25 aggregate replay")
    parser.add_argument("--frontier-runs", type=Path, help="Post-hoc frontier receipts scored after the locked round")
    parser.add_argument("--out", type=Path, help="Write a standalone comparison report")
    parser.add_argument("--json", type=Path, required=True)
    parser.add_argument("--hardware", help="Verified CPU model for this run")
    parser.add_argument("--leaderboard", type=Path, help="Replace the marked comparison section in the main leaderboard")
    args = parser.parse_args(argv)
    if args.out is None and args.leaderboard is None:
        parser.error("Pass --leaderboard or --out for the Markdown report")
    if args.burgold_replay and args.cellgemma_runs:
        parser.error("CellGemma's original locked-test receipts require a corrected-cohort replay")
    if args.frontier_runs and not args.burgold_replay:
        parser.error("The post-hoc frontier receipts use the corrected locked test and require the corrected replay")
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
    stray = {name for cohort in (receipts, registered_receipts) for reports in cohort.values()
             for name in reports} - set(models)
    if stray:
        parser.error("Registered and pilot reports contain methods outside the registered roster: "
                     + ", ".join(sorted(stray)))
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
    cellgemma_runs = None
    if args.cellgemma_runs:
        name, rows, extra_footprints, extra_receipts, extra_locks, strata = attach_cellgemma(
            args.cellgemma_runs, registered_rows, registered_receipts,
        )
        cellgemma_runs = {"registered": name, "attempts": extra_locks, "inputs": extra_receipts}
        models = (*models, name)
        registered_rows = pd.concat([registered_rows, rows], ignore_index=True)
        registered_footprints.update({key: value for key, value in extra_footprints.items() if key[1] == name})
        for split, receipts_by_method in extra_receipts.items():
            registered_receipts[split][name] = receipts_by_method[name]
    burgold = None
    if args.burgold_replay:
        from tools.burgold_results import read_overlay, variants
        from tools.replay_burgold import SCIMILARITY

        burgold = read_overlay(args.burgold_replay)
        corrected = pd.DataFrame(burgold["rows"])
        registered_rows = pd.concat([registered_rows.loc[registered_rows.split.ne("test")], variants(corrected)],
                                    ignore_index=True)
        for key, profile in burgold["footprints"].items():
            split, name = key.split("/", 1)
            previous = registered_footprints.get((split, name), {})
            asset_bytes = (burgold["attempts"][key]["assets"]["bank_bytes"] if name == SCIMILARITY
                           else profile.get("model_bytes", previous.get("embedding_input_bytes", 0)))
            registered_footprints[split, name] = {**previous, **profile, "cpu": args.hardware,
                                                "embedding_input_bytes": asset_bytes}
        if corrected.model.eq(SCIMILARITY).any():
            models = (*models, SCIMILARITY)
        if "cellgemma" in burgold:
            models = (*models, burgold["cellgemma"]["registered"])
    footprint = {name: f for (split, name), f in footprints.items() if split == "dev"}
    registered_dev = {name: f for (split, name), f in registered_footprints.items() if split == "dev"}
    pilot_failures, registered_failures = {}, {}
    for directory, failures, splits in ((args.runs, pilot_failures, {"dev"}),
                                        (registered_dir, registered_failures, registered_splits | {"test", "fresh"})):
        for path in sorted(directory.glob("*.failure.json")):
            failure = load_json(path)
            if failure["split"] in splits and failure["model"] in models:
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
    overall = overall_scores(results["registered"], models)
    overall_resources = {}
    if burgold:
        for method in models:
            profiles = [burgold["footprints"].get(f"{track}/{method}") for track in ("test", "fresh")]
            if all(profiles):
                overall_resources[method] = (max(profile["peak_ram_mib"] for profile in profiles),
                                             sum(profile["cpu_s"] for profile in profiles))
    resource_header = " Peak RAM MiB | CPU s |" if burgold else ""
    resource_rule = " ---: | ---: |" if burgold else ""

    def holdout_resources(method):
        if not burgold:
            return ""
        return " {:.2f} | {:.2f} |".format(*overall_resources[method]) if method in overall_resources else " — | — |"

    beyond_rules = [row["model"] for row in overall["scores"] if row["model"] not in {"ADD", "MIN", "MID"}]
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

    audit = load_json(ROOT / "leaderboard/external-audit.json")
    if burgold:
        test_noise = audit["registered_noise_vs_mid"]["test"]
        baseline = registered_rows.loc[
            registered_rows.split.eq("test") & registered_rows.model.eq("MID") & registered_rows.k.eq(0)
        ]
        anchor = baseline.loc[baseline.lab.eq("BURGOLD25"), "mid"].item()
        test_noise["by_unit"]["BURGOLD25"] = burgold["burgold"]["noise_mse"] / anchor
        ratios = baseline.assign(noise=baseline.unit.map(test_noise["by_unit"])).dropna(subset=["noise"])
        test_noise["covered_ratio_vs_mid"] = (0.0 if ratios.noise.eq(0).any() else
            float(np.exp(ratios.assign(log_noise=np.log(ratios.noise)).groupby("lab").log_noise.mean().mean())))
    restricted = restricted_reports(registered_rows, audit) if not registered_rows.empty else {}
    supplemental_path = ROOT / "leaderboard/supplemental-results.json"
    supplemental = load_json(supplemental_path) if supplemental_path.is_file() else {}
    if supplemental:
        receipt = load_json(supplemental_path.with_name("supplemental-registration.json"))
        payload = {name: value for name, value in supplemental.items() if name != "sha256"}
        canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
        if (hashlib.sha256(canonical).hexdigest() != supplemental["sha256"]
                or supplemental["registration_sha256"] != receipt["sha256"]
                or supplemental["amendment_sha256"] != receipt["amendment"]["sha256"]
                or supplemental["embedding_retry_sha256"] != receipt["embedding_head_retry"]["sha256"]):
            raise ValueError("Supplemental results do not match their checksummed receipt")
        abbvie = pd.DataFrame([dict(row, model=item["model"] if row["variant"] == "frozen"
                                    or item["model"] == "FS_LIN5_lam" else item["model"] + " + k-shot",
                                    mse=row["ratio"], mid=1.0)
                               for item in supplemental["completed"] for row in item["scores"]["abbvie"]])
        if not abbvie.empty:
            restricted["ABBVIE25"] = {"track": "exploratory", "noise": supplemental["abbvie_noise_vs_mid"],
                                     "scores": lab_scores(abbvie)}

    text = [
        "# Registered external comparison", "",
        f"{len(models)} registered methods, 17 rebuilt development labs, and k = 0, 5, 10, 20, 50 on every main track.", "",
        "## Leaderboard views", "",
        "<details>", f"<summary>{'Adapted leaderboard and Overall score' if burgold else 'Overall score'}</summary>", "",
        "Each method contributes its k-shot MSE / MID on the locked test and retrospective SHEN26 at "
        "k = 5, 10, 20 and 50. The eight ratios receive equal weight. Pass all eight evaluations to receive a rank.", "",
        "`Opal-Bench score = 100 / geometric_mean(the eight MSE / MID ratios)`", "",
        "Higher is better. A ratio of 1.000 in every cell gives 100 points. The track columns show each "
        "holdout's geometric mean across the four budgets. Equal displayed scores share a rank. Development, "
        "zero-shot, supplemental and historical results appear in the detailed tables.", "",
        *(["Setting aside the calibrated ADD, MIN and MID rules, the top three by overall score are "
           f"{beyond_rules[0]}, {beyond_rules[1]} and {beyond_rules[2]}, in that order.", ""]
          if len(beyond_rules) >= 3 else []),
        ("The Overall formula was introduced after the original round and preregistered for the corrected replay. "
         if burgold else "The scoring formula was defined after the registered round. ")
        + ("No method pair reached Holm significance on either holdout at any individual budget. "
           if not any(pair["p_holm"] < 0.05 for key, table in results["registered"].items()
                      if not key.startswith("dev/") for pair in table["comparisons"]) else "")
        + "[Scoring code](../tools/external_report.py) · "
        "[Full-precision scores](external-results.json)", "",
        f"- Locked test. {noise_note(audit['registered_noise_vs_mid'].get('test'))}",
        f"- SHEN26. {noise_note(audit['registered_noise_vs_mid'].get('fresh'))}", "",
        "| Rank | Method | Opal-Bench score ↑ | Locked test MSE / MID ↓ | SHEN26 MSE / MID ↓ |" + resource_header,
        "| ---: | --- | ---: | ---: | ---: |" + resource_rule,
        *(f"| {row['rank']} | {row['model']} | {row['score']:.3f} | {row['track_ratios']['test']:.3f} | "
          f"{row['track_ratios']['fresh']:.3f} |{holdout_resources(row['model'])}" for row in overall["scores"]),
        "", OPAL_NOTE, "",
        *(["Unranked due to incomplete holdout coverage. " + ", ".join(overall["unranked"]) + ".", ""]
          if overall["unranked"] else []),
        "</details>", "",
        *(["Post-hoc entries scored after the locked round are not in this table. "
           "See [the post-hoc frontier round](#post-hoc-frontier-round) for their joint ranking.", ""]
          if args.frontier_runs else []),
        f"**Conflict of interest.** The Tiny Intelligence Lab developed Opal-Bench and {OPAL}. The team had seen "
        "every public track before this round. Outside entrants may have had less access.", "",
        *(line
          for split, record in locks.items()
          if record["attempt"] and record["attempt"].get("review_mode") == "sole-researcher-retrospective"
          for line in (f"The sole researcher {'completed' if record['completion'] else 'started'} the "
                       f"{TRACK_NAMES[split].replace('Locked', 'locked').replace('Retrospective ', '')} "
                       "attempt under the retrospective protocol. "
                       "Independent validation was unavailable.", "")),
        "The [machine-readable report](external-results.json) contains full-precision estimates, method input "
        "receipts and the Holm-adjusted p-value for every evaluated method pair.", "",
        "Point ranks use the displayed three-decimal score. Equal displayed scores share a rank. "
        "The Holm-adjusted test uses full-precision paired lab errors. "
        "A singleton cohort has no sampling interval.", "",
        "The 17-lab development comparison uses exact two-sided sign flips as of the 2026-11-29 reporting "
        "amendment. This uses the original saved errors and bootstrap intervals.", "",
        "## Registered development and holdout evaluation", "",
    ]
    if burgold:
        from tools.burgold_results import summarize_breakdowns
        from tools.replay_burgold import registration

        technology = {lab: title for title, labs in registration()["protocol"]["technology"].items() for lab in labs}
        strata_rows = pd.DataFrame(burgold["strata"])
        breakdowns = summarize_breakdowns(registered_rows, variants(strata_rows), technology)
        adapted_tables = {}
        for (track, k), block in registered_rows.loc[registered_rows.k.gt(0)].groupby(["split", "k"]):
            adapted = block.model.str.endswith(" + k-shot") | block.model.eq("FS_LIN5_lam")
            adapted_tables[f"{track}/{k}"] = summarize(block.loc[adapted], anchor="MID + k-shot")
        zero = {}
        for track in ("test", "fresh"):
            zero[track] = {entry["model"]: entry["ratio"] for entry in results["registered"][f"{track}/0"]["scores"]}
        common = set(zero["test"]) & set(zero["fresh"])
        zero_rows = sorted(
            (100 / np.sqrt(zero["test"][name] * zero["fresh"][name]), name) for name in common
        )[::-1]
        zero_ranks = displayed_ranks([points for points, _ in zero_rows], descending=True)
        burgold_summary = {"zero_shot": [
            dict(rank=rank, model=name, points=points, locked_test=zero["test"][name], shen26=zero["fresh"][name])
            for rank, (points, name) in zip(zero_ranks, zero_rows, strict=True)
        ], "adapted_tables": adapted_tables, "technology": technology, "breakdowns": breakdowns,
            "footprints": burgold["footprints"],
            "attempts": burgold["attempts"], "failures": burgold["failures"], "audit": burgold["burgold"],
            "retries": burgold["retries"], "strata_source_sha256": burgold["strata_source_sha256"],
            "scimilarity_selection": burgold.get("scimilarity_selection")}
        zero_text = ["### Zero-shot leaderboard", "",
                     "This score uses only k = 0 on the locked test and SHEN26, with equal weight for both tracks.", "",
                     "| Rank | Method | Opal-Bench score | Locked test MSE / MID | SHEN26 MSE / MID |" + resource_header,
                     "| ---: | --- | ---: | ---: | ---: |" + resource_rule]
        zero_text.extend(
            f"| {rank} | {name} | {points:.3f} | {zero['test'][name]:.3f} | {zero['fresh'][name]:.3f} |"
            f"{holdout_resources(name)}"
            for rank, (points, name) in zip(zero_ranks, zero_rows, strict=True)
        )
        position = text.index("## Registered development and holdout evaluation")
        text[position:position] = [*zero_text, ""]
    frontier_summary = None
    if args.frontier_runs:
        from tools.burgold_results import variants

        info = attach_frontier(args.frontier_runs, registered_rows)
        registration_receipt = info["registration"]
        protocol = registration_receipt["protocol"]
        post_names = list(protocol["models"])
        joint = pd.concat([registered_rows, variants(info["rows"])], ignore_index=True)
        joint_tables = {}
        for (track, k), block in joint.groupby(["split", "k"]):
            if k == 0:
                joint_tables[f"{track}/0"] = summarize(block)
            else:
                adapted = block.model.str.endswith(" + k-shot") | block.model.eq("FS_LIN5_lam")
                joint_tables[f"{track}/{k}"] = summarize(block.loc[adapted], anchor="MID + k-shot")
        joint_overall = overall_scores(joint_tables, (*models, *post_names))
        registered_rank = {row["model"]: row["rank"] for row in overall["scores"]}
        for row in joint_overall["scores"]:
            row["registered_rank"] = registered_rank.get(row["model"])
            row["post_hoc"] = row["model"] in post_names
        joint_zero = {track: {entry["model"]: entry["ratio"] for entry in joint_tables[f"{track}/0"]["scores"]}
                      for track in ("test", "fresh")}
        zero_pairs = sorted(((100 / np.sqrt(joint_zero["test"][name] * joint_zero["fresh"][name]), name)
                             for name in set(joint_zero["test"]) & set(joint_zero["fresh"])), reverse=True)
        zero_joint_ranks = displayed_ranks([points for points, _ in zero_pairs], descending=True)
        joint_zero_shot = [dict(rank=rank, model=name, points=points, locked_test=joint_zero["test"][name],
                                shen26=joint_zero["fresh"][name], post_hoc=name in post_names)
                           for rank, (points, name) in zip(zero_joint_ranks, zero_pairs, strict=True)]
        post_scores = {}
        for name in post_names:
            post_scores[name] = {}
            for track in TRACK_NAMES:
                for k in BUDGETS:
                    label = name if k == 0 else f"{name} + k-shot"
                    post_scores[name][f"{track}/{k}"] = next(
                        row for row in joint_tables[f"{track}/{k}"]["scores"] if row["model"] == label)
        significant = sorted({(key, pair["a"], pair["b"]) for key, table in joint_tables.items()
                              if not key.startswith("dev/") for pair in table["comparisons"]
                              if pair["p_holm"] < 0.05
                              and (model_variant(pair["a"])[0] in post_names or model_variant(pair["b"])[0] in post_names)})
        mark = frontier_mark
        text_block = [
            "## Post-hoc frontier round", "",
            "This round adds seven CPU adapters (\u2020) after the locked round. "
            "**It is not preregistered.** All development, locked-test and SHEN26 scoring finished before this round was "
            f"registered ({protocol['timing']['scoring_window_ist']}; registration "
            f"{registration_receipt['timestamp_ist']}). Each adapter's configuration was chosen by the registered "
            "three-point leave-one-lab-out development rule and each holdout was scored once at that configuration. "
            "The authors had already seen the locked results and the public board when they chose which model "
            "families to add. The registered rows above, and their Overall scores, are unchanged. "
            "The table below applies the same Overall formula to all entries together. "
            "A joint rank does not make a post-hoc row preregistered.", "",
            f"The receipts come from a separate {protocol['harness']['host']} host that ran the official worker one "
            "model at a time with one CPU thread. They carry no per-run input fingerprints. Resource figures are "
            "not comparable with the registered hardware. Every receipt matches the registered MID anchor on "
            "every unit, draw and budget.", "",
            "The scoring host ran an unhashed copy of the adapters, so its identity with the committed adapters "
            "is unverified. The registration records the hashes of the committed adapters only.", "",
            "No joint pair involving a post-hoc entry reached Holm significance on either holdout at any individual "
            "budget." if not significant else
            "Holm-significant pairs involving a post-hoc entry: " + "; ".join(
                f"{key} {a} vs {b}" for key, a, b in significant) + ".", "",
            "Excluded and not scored: " + "; ".join(f"{name} ({reason})" for name, reason in protocol["excluded"].items())
            + ".", "",
            "### Joint Overall ranking", "",
            "| Rank | Method | Status | Opal-Bench score ↑ | Locked test MSE / MID ↓ | SHEN26 MSE / MID ↓ | Registered-board rank |",
            "| ---: | --- | --- | ---: | ---: | ---: | ---: |",
            *(f"| {row['rank']} | {row['model']}{(' ' + mark(row['model'])) if row['post_hoc'] else ''} | "
              f"{'post-hoc' if row['post_hoc'] else 'registered'} | {row['score']:.3f} | "
              f"{row['track_ratios']['test']:.3f} | {row['track_ratios']['fresh']:.3f} | "
              f"{row['registered_rank'] if row['registered_rank'] is not None else '—'} |"
              for row in joint_overall["scores"]),
            "", OPAL_NOTE, "",
            "### Joint zero-shot ranking", "",
            "| Rank | Method | Status | Opal-Bench score | Locked test MSE / MID | SHEN26 MSE / MID |",
            "| ---: | --- | --- | ---: | ---: | ---: |",
            *(f"| {row['rank']} | {row['model']}{(' ' + mark(row['model'])) if row['post_hoc'] else ''} | "
              f"{'post-hoc' if row['post_hoc'] else 'registered'} | {row['points']:.3f} | "
              f"{row['locked_test']:.3f} | {row['shen26']:.3f} |" for row in joint_zero_shot),
            "", "### Post-hoc entries by track and budget", "",
            "MSE / MID with the joint point rank in parentheses. k > 0 columns use the adapted variant.", "",
            "| Method | Track | " + " | ".join(f"k = {k}" for k in BUDGETS) + " |",
            "| --- | --- | " + " | ".join("---:" for _ in BUDGETS) + " |",
            *(f"| {name} {mark(name)} | {TRACK_NAMES[track]} | " + " | ".join(
                f"{post_scores[name][f'{track}/{k}']['ratio']:.3f} ({post_scores[name][f'{track}/{k}']['rank']})"
                for k in BUDGETS) + " |" for name in post_names for track in TRACK_NAMES),
            "", "### Post-hoc development selection and footprint", "",
            "| Method | Selected config | Fitted + target params | Peak MiB | Train CPU s | CPU s / 1k | Host |",
            "| --- | ---: | ---: | ---: | ---: | ---: | --- |",
            *(f"| {name} {mark(name)} | {protocol['models'][name]['selected_config']} | "
              f"{info['footprints']['dev', name]['params']} + {info['footprints']['dev', name]['calibration_params']} | "
              f"{info['footprints']['dev', name]['peak_ram_mib']:.2f} | "
              f"{info['footprints']['dev', name]['training_cpu_s']:.3f} | "
              f"{info['footprints']['dev', name]['inference_cpu_s_per_1000']:.5f} | "
              f"{info['footprints']['dev', name]['platform']} |" for name in post_names), ""]
        position = text.index("## Registered development and holdout evaluation")
        text[position:position] = text_block
        frontier_summary = dict(
            registration_sha256=registration_receipt["sha256"], timestamp_ist=registration_receipt["timestamp_ist"],
            models=post_names, overall=joint_overall, zero_shot=joint_zero_shot, scores=post_scores,
            holm_significant_pairs=[list(item) for item in significant],
            joint_comparisons={key: table["comparisons"] for key, table in joint_tables.items()},
            footprints={split: {name: info["footprints"][split, name] for name in post_names}
                        for split in ("dev", "test", "fresh")},
            selections=info["selections"], trial_profiles=info["trials"],
            excluded=protocol["excluded"], protocol=protocol)
    for track, title in TRACK_NAMES.items():
        for k in BUDGETS:
            report = results["registered"].get(f"{track}/{k}")
            if report is not None:
                label = f"{title}, k = {k}" + (" (zero-shot)" if k == 0 else "")
                show_variants = k > 0
                if burgold and k > 0:
                    report = adapted_tables[f"{track}/{k}"]
                    label += " (adapted)"
                text.extend(["<details>", f"<summary>{label}</summary>", "",
                             noise_note(audit["registered_noise_vs_mid"].get(track)), "",
                             *describe(report, show_variants=show_variants,
                                       footprints=burgold["footprints"] if burgold else None, track=track),
                             OPAL_NOTE, "", "</details>", ""])

    if burgold:
        text.extend(["## Technology and variance", "",
                     "SHEN26 and all four locked-test labs use Cas9 knockouts, including paired Cas9. "
                     "Those holdouts cannot establish performance on CRISPRi, Cas12a or CHyMErA.", "",
                     "Pair variance uses independently rebuilt development lines and omits the target lab for "
                     "development folds. The unknown stratum covers pairs seen in fewer than two reference lines. "
                     "Resource figures measure the whole replay for each method and track.", "",
                     "| Technology | Labs |", "| --- | --- |"])
        from tools.audit_external import RESTRICTED

        for title, labs in registration()["protocol"]["technology"].items():
            labels = [f"{lab} (restricted)" if lab in RESTRICTED else lab for lab in labs]
            text.append(f"| {title} | {', '.join(labels)} |")
        text.append("")
        for field, title in (("comparison", "Knockout and CRISPRi"), ("technology", "Technology"),
                             ("stratum", "Single-effect variance")):
            text.extend(["<details>", f"<summary>{title} by track and budget</summary>", ""])
            for table in breakdowns[field]:
                text.extend([f"#### {TRACK_NAMES[table['track']]}, k = {table['k']}, {table['group']}", "",
                             *describe(table, show_variants=table["k"] > 0,
                                       footprints=burgold["footprints"], track=table["track"])])
            text.extend(["</details>", ""])
        text.extend(["<details>", "<summary>Peak RAM and CPU by method and track</summary>", "",
                     "| Track | Method | Peak RAM MiB | Process CPU s |",
                     "| --- | --- | ---: | ---: |"])
        for key, profile in sorted(burgold["footprints"].items()):
            track, name = key.split("/", 1)
            text.append(f"| {TRACK_NAMES[track]} | {name} | {profile['peak_ram_mib']:.2f} | {profile['cpu_s']:.2f} |")
        text.extend(["", "</details>", ""])
        if "cellgemma" in burgold:
            cellgemma = burgold["cellgemma"]
            winner = cellgemma["registered"]
            reference = registered_rows.loc[~registered_rows.model.isin([winner, f"{winner} + k-shot"])]
            route_summaries = {}
            for method, raw_rows in cellgemma["finalist_rows"].items():
                route_summaries[method] = {}
                trial = pd.concat([reference, variants(pd.DataFrame(raw_rows))], ignore_index=True)
                for (track, k), block in trial.groupby(["split", "k"]):
                    anchor = "MID"
                    if k > 0:
                        block = block.loc[block.model.str.endswith(" + k-shot") | block.model.eq("FS_LIN5_lam")]
                        anchor = "MID + k-shot"
                    stats = summarize(block, anchor=anchor)
                    method_label = method if k == 0 else f"{method} + k-shot"
                    route_summaries[method][f"{track}/{k}"] = next(row for row in stats["scores"]
                                                                    if row["model"] == method_label)
            burgold_summary["cellgemma"] = {**{key: value for key, value in cellgemma.items() if key != "finalist_rows"},
                                            "route_scores": route_summaries}
            route_b_status = burgold.get("cellgemma_route_b_status")
            display_name = f"{winner} (embedding baseline)" if route_b_status else winner
            text.extend(["### CellGemma evaluation", "",
                         "CellGemma was built to predict gene expression and was adapted here to predict growth.",
                         f"{winner} is the registered row because it had the lowest development selection error.", ""])
            if route_b_status:
                burgold_summary["cellgemma"].update(route_b_status=route_b_status, display_name=display_name)
                text.extend([f"Route B. {route_b_status}", ""])
            text.extend(["| Route | Track | k | MSE / MID | Point rank |", "| --- | --- | ---: | ---: | ---: |"])
            for method, tables in route_summaries.items():
                for key, row in tables.items():
                    track, k = key.split("/")
                    text.append(f"| {method} | {TRACK_NAMES[track]} | {k} | {row['ratio']:.3f} | {row['rank']} |")
            profile = cellgemma["inference"]["footprint"]
            qualifier = (" These measurements cover the recorded sessions. One interrupted session lacks resource accounting."
                         if profile.get("unmeasured_interrupted_sessions") else "")
            text.extend(["", f"GPU precompute recorded {profile['gpu_hours']:.2f} hours on the {profile['gpu']}. "
                         f"Peak reserved VRAM was {profile['peak_vram_mib']:.2f} MiB and peak host RAM was "
                         f"{profile['gpu_precompute_peak_ram_mib']:.2f} MiB. The process used "
                         f"{profile['gpu_precompute_cpu_s']:.2f} CPU seconds. "
                         f"The BF16 checkpoint was {profile['model_bytes']:,} bytes.{qualifier}", ""])
        if burgold["failures"]:
            text.extend(["### Pending or incomplete entries", ""])
            text.extend(f"- **{key}**. {reason}." for key, reason in sorted(burgold["failures"].items()))
            text.append("")

    if cellgemma_runs:
        from opal_bench.external.cellgemma import registration

        winner = cellgemma_runs["registered"]
        technologies = registration()["protocol"]["reporting"]["technologies"]
        breakdowns = cellgemma_breakdowns(registered_rows, results["registered"], winner, strata, technologies)
        cellgemma_runs["breakdowns"] = breakdowns
        text.extend(["## CellGemma breakdowns", "",
                     "Zero-shot uses the full screen. The frozen and adapted columns use identical evaluation draws.", "",
                     "| Track | k | Zero-shot MSE / MID | Frozen MSE / MID | Adapted MSE / MID |",
                     "| --- | ---: | ---: | ---: | ---: |"])
        for entry in breakdowns["adaptation"]:
            adapted = f"{entry['adapted']:.3f}" if entry["adapted"] is not None else "—"
            text.append(f"| {TRACK_NAMES[entry['track']]} | {entry['k']} | {entry['zero_shot']:.3f} | "
                        f"{entry['frozen_same_draws']:.3f} | {adapted} |")
        for field, title in (("technology", "Screening technology"), ("variance_stratum", "Growth variance strata")):
            text.extend(["", f"### {title}", "",
                         "| Track | k | Group | Labs | Units | Variant | Point rank | MSE / MID [95% CI] |",
                         "| --- | ---: | --- | ---: | ---: | --- | ---: | ---: |"])
            for entry in breakdowns[field]:
                for item in entry["scores"]:
                    method, variant = model_variant(item["model"])
                    if method == winner:
                        interval = "" if item["interval"] is None else " [" + ", ".join(
                            f"{end:.3f}" for end in item["interval"]
                        ) + "]"
                        text.append(f"| {TRACK_NAMES[entry['track']]} | {entry['k']} | {entry['group']} | "
                                    f"{entry['labs']} | {entry['units']} | {variant} | {item['rank']} | "
                                    f"{item['ratio']:.3f}{interval} |")
        text.append("")

    text.extend(["## Restricted-licence labs", "",
                 "These tables report per-lab scores for the registered methods. Each cell shows MSE / MID "
                 "and its within-lab rank. Raw inputs and rebuilt labels stay outside the checkout. The public "
                 "checkout reproduces these scores from aggregate error summaries and checksummed receipts.", "",
                 "DU17 is part of registered development. HAN17, KLINGBEIL24 and SCHEMATIC25 are part of the "
                 "registered locked test. ABBVIE25 was excluded from the 17-lab round because its original "
                 "integer construct counts could not be verified. The supplemental ABBVIE25 evaluation uses "
                 "the published-abundance candidate as an exploratory holdout. PARPI25 is pending a verified "
                 "source and licence. [Supplemental registration](supplemental-registration.json)", ""])
    for lab, report in restricted.items():
        text.extend([f"### {lab} (restricted licence)", "", noise_note(report["noise"]), "",
                     *describe_lab(report["scores"])])

    text.extend(["## Held-out genes and strong interactions", "",
                 "These supplemental evaluations use the frozen registered configurations on rebuilt development "
                 "with 20 calibration pairs per fold or lab. Task b excludes both held-out genes from in-lab "
                 "training and calibration. Task c ranks strong-negative interactions by ADD minus predicted growth. "
                 "The [registration](supplemental-registration.json) defines both protocols.", ""])
    if supplemental:
        for track, title, field, descending in (("b", "Held-out genes", "MSE / MID", False),
                                                ("c", "Strong-negative interactions", "Median AUROC", True)):
            entries = []
            for item in supplemental["completed"]:
                scores = pd.DataFrame(item["scores"][track])
                if track == "b":
                    totals = scores.groupby("lab")[["sse", "mid_sse"]].sum()
                    values = totals.sse / totals.mid_sse
                    value = float(np.exp(np.log(values).mean()))
                else:
                    values = scores.auroc.dropna()
                    value = float(values.median())
                entries.append((value, item["model"], len(values)))
            entries.sort(key=lambda row: (-row[0] if descending else row[0], row[1]))
            ranks = displayed_ranks([row[0] for row in entries], descending=descending)
            text.extend([f"### {title}", "", noise_note(None), "",
                         f"| Method | Point rank | {field} | Labs |", "| --- | ---: | ---: | ---: |"])
            text.extend(f"| {name} | {rank} | {value:.3f} | {n} |"
                        for (value, name, n), rank in zip(entries, ranks))
            text.extend(["", OPAL_NOTE, ""])
        text.extend(["Task b uses the MID fallback for Opal because its fixed checkpoint has no verified "
                     "fold-specific training roster. Its k-shot correction uses eligible calibration pairs. "
                     "The nine embedding heads fit their point estimates on the eligible fold and omit the "
                     "second-lab interval reference.", ""])
        n = len(supplemental["completed"])
        text.extend([f"{n} methods completed the original supplemental evaluation. "
                     "The [supplemental receipts](supplemental-results.json) include attempt times and failures.", ""])

    text.extend(["## Run status by model", "",
                 "The [archived amendments](external-receipts.zip) document the registered roster and attempts.", "",
                 "| Model | Rebuilt development | Locked test | SHEN26 |",
                 "| --- | --- | --- | --- |",
                 *(f"| {name} | {row['dev']} | {row['test']} | {row['fresh']} |" for name, row in statuses.items()),
                 "", OPAL_NOTE, "", "## Registered development footprint", "",
                 "Footprints use one CPU thread. The byte count covers the embedding or pretrained files used "
                 "by the scorer. Training CPU time sums the development-fold fits. Inference timing includes "
                 "target calibration. GenePert and Opal cache frozen predictions in the repeated-draw report.", "",
                 "| Model | Fitted + target params | Embedding MiB | Peak MiB | Train CPU s | CPU s / 1k | Hardware |",
                 "| --- | ---: | ---: | ---: | ---: | ---: | --- |"])
    for name in models:
        if name in registered_dev:
            f = registered_dev[name]
            hardware = f["cpu"] if cellgemma_runs and name == cellgemma_runs["registered"] else args.hardware or f["cpu"]
            text.append(f"| {name} | {f['params']} + {f['calibration_params']} | "
                        f"{f.get('embedding_input_bytes', f.get('model_bytes', 0)) / 2**20:.2f} | {f['peak_ram_mib']:.2f} | "
                        f"{f['training_cpu_s']:.3f} | {f['inference_cpu_s_per_1000']:.5f} | {hardware} |")
    if cellgemma_runs:
        f = registered_dev[cellgemma_runs["registered"]]
        text.extend(["", f"CellGemma GPU precomputation used {f['gpu']} for {f['gpu_hours']:.3f} hours, "
                     f"with peak VRAM {f['peak_vram_mib']:.2f} MiB, "
                     f"peak RAM {f['gpu_precompute_peak_ram_mib']:.2f} MiB, and "
                     f"{f['gpu_precompute_cpu_s']:.2f} CPU seconds."])
    text.extend(["", OPAL_NOTE, "", f"{frontier} transfers a module representation into a scalar readout.", ""])
    for cohorts, level in (({"registered"}, "##"), ({"pilot", "historical"}, "###")):
        if level == "###":
            text.extend(["## Historical (not the official ranking)", "",
                         "The shipped pilot selected and reported on the same historically normalized development folds. "
                         "The archived runs used an earlier cohort. NET_MLP and NET_ATT training code is unavailable "
                         "in this checkout.", "",
                         "### Shipped pilot status", "",
                         "| Model | Shipped pilot |", "| --- | --- |",
                         *(f"| {name} | {row['pilot']} |" for name, row in statuses.items()), ""])
            for label, title in (("pilot", "Shipped development pilot"), ("historical", "Published historical rows")):
                if not results[label]:
                    continue
                text.extend([f"### {title}", ""])
                for track, track_name in TRACK_NAMES.items():
                    for k in BUDGETS:
                        report = results[label].get(f"{track}/{k}")
                        if report is not None:
                            text.extend([f"#### {track_name}, k = {k}", "",
                                         *describe(report, show_variants=label == "pilot" and k > 0)])
        text.extend([f"{level} Rank agreement across tracks", "",
                     "| Cohort | Track and k | Track and k | Common methods | Kendall τ-b |",
                     "| --- | --- | --- | ---: | ---: |"])
        for row in agreement:
            if row["cohort"] not in cohorts:
                continue
            value = f"{row['tau']:.3f}" if row["tau"] is not None else "unavailable"
            text.append(f"| {row['cohort']} | {row['a']} | {row['b']} | {row['methods']} | {value} |")
        text.extend(["", OPAL_NOTE, ""] if level == "##" else [""])
    if burgold and (cellgemma_display := burgold_summary.get("cellgemma", {}).get("display_name")):
        registered_name = burgold_summary["cellgemma"]["registered"]
        text = [line.replace(registered_name, cellgemma_display) for line in text]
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
        section = "\n".join(["## Registered external comparison", *text[1:]]).rstrip()
        if cellgemma_runs:
            prefix = prefix.replace("Its preregistered adaptation targets growth and is awaiting GPU precomputation.",
                                    "Its registered ridge adaptation predicts growth.")
        if burgold and "cellgemma" in burgold:
            prefix = prefix.replace("Its preregistered growth adaptation remains unscored after GPU precomputation "
                                    "stopped with a CUDA error.", "Its registered ridge adaptation predicts growth.")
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
    comparison_tables = [table["comparisons"] for cohort in ("pilot", "registered")
                         for table in results[cohort].values()]
    if frontier_summary:
        comparison_tables.extend(frontier_summary["joint_comparisons"].values())
    for comparisons in comparison_tables:
        for pair in comparisons:
            pair["a"], pair["a_variant"] = model_variant(pair["a"])
            pair["b"], pair["b_variant"] = model_variant(pair["b"])
    args.json.write_text(json.dumps({**results, "overall": overall, "agreement": agreement, "footprint": by_track,
                                    "hardware": args.hardware, "selections": selections["pilot"],
                                    "trial_profiles": trial_profiles["pilot"],
                                    "registered_selections": selections.get("registered", {}),
                                    "registered_trial_profiles": trial_profiles.get("registered", {}),
                                    "report_inputs": receipts, "registered_report_inputs": registered_receipts,
                                    "registered_footprints": {split: {name: f for (track, name), f in registered_footprints.items()
                                                                     if track == split} for split in ("dev", "test", "fresh")},
                                    "model_status": statuses, "locked_attempts": locks,
                                    **({"cellgemma_round": cellgemma_runs} if cellgemma_runs else {}),
                                    **({"burgold_correction": burgold_summary} if burgold else {}),
                                    **({"post_hoc_frontier": frontier_summary} if frontier_summary else {}),
                                    "restricted_labs": restricted, "registered_noise_vs_mid": audit["registered_noise_vs_mid"],
                                    "failures": [failure for entries in (pilot_failures, registered_failures)
                                                 for group in entries.values() for failure in group]}, indent=2,
                                    allow_nan=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
