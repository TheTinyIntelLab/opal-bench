"""Publish aggregate summaries from local supplemental score receipts."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

from opal_bench.external import score
from tools.score_supplemental import load_registration, load_rerun


def validate_coverage(method, tables, units, folds, labs):
    variants = {("k-shot", k, draw) for k in score.BUDGETS if k for draw in range(20)}
    if method != "FS_LIN5_lam":
        variants.add(("frozen", 0, 0))
        variants.update(("frozen", k, draw) for k in score.BUDGETS if k for draw in range(20))
    expected = {(unit, variant, k, draw) for unit in units for variant, k, draw in variants}
    actual = {(row["unit"], row["variant"], row["k"], row["draw"]) for row in tables["abbvie"]}
    if actual != expected or len(tables["abbvie"]) != len(expected):
        raise ValueError(f"ABBVIE25 receipt has missing, duplicate or unexpected draws for {method}")
    actual_folds = {(row["lab"], row["fold"]): row["n"] for row in tables["b"]}
    if actual_folds != folds or len(tables["b"]) != len(folds):
        raise ValueError(f"Held-out-gene receipt differs from the registered fold roster for {method}")
    actual_labs = {row["lab"] for row in tables["c"]}
    if actual_labs != labs or len(tables["c"]) != len(labs):
        raise ValueError(f"Strong-interaction receipt differs from the registered lab roster for {method}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path)
    parser.add_argument("--amended-runs", type=Path)
    parser.add_argument("--embedding-retry-runs", type=Path)
    parser.add_argument("--rerun", type=Path, help="Collect a separately registered rerun")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    archives = (args.runs, args.amended_runs, args.embedding_retry_runs)
    if (args.rerun and any(archives)) or (not args.rerun and not all(archives)):
        parser.error("Use --rerun or supply all three historical run directories")
    if args.rerun and args.output.resolve().is_relative_to(score.ROOT):
        parser.error("Keep rerun summaries outside the checkout")
    registration = load_registration()
    rerun = load_rerun(args.rerun, registration) if args.rerun else None
    plan = registration["plan"]
    amendment = registration["amendment"]
    retry = registration["embedding_head_retry"]
    audit = score.load_json(score.ROOT / "leaderboard/external-audit.json")
    by_unit = audit["replicate_rebuilds"]["ABBVIE25.published.audit"]["units"]
    folds = {(lab, int(fold)): n for lab, counts in audit["supplemental_gene_folds"].items()
             for fold, n in counts.items()}
    labs = set(audit["rebuilt_development"]["labs"])
    completed, failed = [], []
    noise = None
    for method in plan["methods"]:
        if rerun:
            directory, expected_hash = args.rerun, rerun["sha256"]
        elif method in retry["plan"]["methods"]:
            directory, expected_hash = args.embedding_retry_runs, retry["sha256"]
        elif method in amendment["plan"]["methods"]:
            directory, expected_hash = args.amended_runs, amendment["sha256"]
        else:
            directory, expected_hash = args.runs, registration["sha256"]
        path = directory / f"{method}.json"
        attempt_path = directory / f"{method}.attempt.json"
        attempt = score.load_json(attempt_path) if attempt_path.is_file() else None
        if attempt and attempt["registration_sha256"] != expected_hash:
            parser.error(f"Registration hash mismatch for {method}")
        if not path.is_file():
            stderr = directory / f"{method}.log"
            log_lines = stderr.read_text(encoding="utf-8").splitlines() if stderr.is_file() else []
            reason = next((line for line in reversed(log_lines) if line.strip()), None)
            failed.append({"model": method, "attempt": attempt,
                           "reason": reason or ("No completion receipt" if attempt else "No score attempt")})
            continue
        item = score.load_json(path)
        if not attempt or item["registration_sha256"] != expected_hash or item["model"] != method:
            parser.error(f"Completion disagrees with attempt for {method}")
        tables = item["scores"]
        validate_coverage(method, tables, set(by_unit), folds, labs)
        abbvie = pd.DataFrame(tables["abbvie"])
        abbvie["ratio"] = abbvie.mse / abbvie.mid
        abbvie["log_ratio"] = np.log(abbvie.ratio)
        if method == "MID":
            mid = abbvie.loc[abbvie.k.eq(0)].set_index("unit").mid
            ratios = pd.Series({unit: value["noise_mse"] for unit, value in by_unit.items()}) / mid
            noise = {"units": len(mid), "covered_units": len(ratios),
                     "covered_ratio_vs_mid": float(np.exp(np.log(ratios).mean())),
                     "by_unit": ratios.to_dict()}
        stats = abbvie.groupby(["unit", "variant", "k"]).agg(log_ratio=("log_ratio", "mean"),
                                                            draws=("draw", "size"))
        tables["abbvie"] = [{"unit": unit, "k": int(k), "variant": variant,
                             "ratio": float(np.exp(row.log_ratio)), "draws": int(row.draws)}
                            for (unit, variant, k), row in stats.iterrows()]
        # Preserve lab totals and the exact assessment cohort without retaining pair-level scores.
        held = pd.DataFrame(tables["b"])
        tables["b"] = held.groupby("lab", as_index=False)[["n", "sse", "mid_sse"]].sum().to_dict("records")
        completed.append({**item, "attempt": attempt, "error_receipt_sha256": score.digest(path)})

    published = {"registration_sha256": registration["sha256"], "amendment_sha256": amendment["sha256"],
                 "embedding_retry_sha256": retry["sha256"],
                 "previous_attempts": [*amendment["plan"]["previous_attempts"],
                                       *retry["plan"]["previous_attempts"]],
                 "completed": completed, "failed": failed, "abbvie_noise_vs_mid": noise}
    if rerun:
        published["rerun_sha256"] = rerun["sha256"]
    canonical = json.dumps(published, sort_keys=True, separators=(",", ":")).encode()
    score.write_json(args.output, {**published, "sha256": hashlib.sha256(canonical).hexdigest()})


if __name__ == "__main__":
    main()
