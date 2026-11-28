"""Assemble rebuilt screens into the registered scorer input files."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from opal_bench.external.score import BUDGETS, DEV_EXCLUSIONS, ROOT


def assemble(split, sources, output):
    columns = ["lab", "unit", "key", "a", "b", "sa", "sb", "y"]
    if split == "dev":
        columns.append("scale_c")
    rows = pd.concat([pd.read_csv(path, usecols=columns, float_precision="round_trip") for path in sources],
                     ignore_index=True)
    predictors = ["sa", "sb", "y"]
    if (rows[columns].isna().any().any() or not np.isfinite(rows[predictors]).all().all()
            or not rows.a.lt(rows.b).all() or not rows.key.eq(rows.a + "|" + rows.b).all()
            or rows.duplicated(["lab", "unit", "key"]).any()):
        raise ValueError("Rebuilt inputs require finite growth values and unique canonical keys per unit")

    archive = pd.read_csv(ROOT / "leaderboard" / "rows.csv.gz", usecols=["split", "lab", "unit"])
    roster = ["lab"] if split == "dev" else ["lab", "unit"]
    expected = set(archive.loc[archive.split.eq(split), roster].itertuples(index=False, name=None))
    if split == "dev":
        expected.difference_update((lab,) for lab in DEV_EXCLUSIONS)
    actual = set(rows[roster].itertuples(index=False, name=None))
    if actual != expected:
        raise ValueError(f"Registered {split} roster mismatch. Missing {sorted(expected - actual)}. Extra {sorted(actual - expected)}.")

    if split == "dev":
        if not np.isfinite(rows.scale_c).all() or rows.scale_c.lt(0.1).any():
            raise ValueError("Development lines require a finite single-derived scale of at least 0.1")
        # The historical aggregate averaged raw effects and divided by the
        # mean line scale. Undo the per-line division before aggregating.
        rows[predictors] = rows[predictors].mul(rows.scale_c, axis=0)
        rows = rows.groupby(["lab", "key", "a", "b"], as_index=False).agg(
            sa=("sa", "sum"), sb=("sb", "sum"), y=("y", "sum"), n_lines=("unit", "nunique"),
            scale_c=("scale_c", "sum"),
        )
        rows[predictors] = rows[predictors].div(rows.pop("scale_c"), axis=0)
    sizes = rows.groupby(roster).size()
    if sizes.le(max(BUDGETS)).any() or (split == "fresh" and not sizes.eq(765).all()):
        raise ValueError("Rebuilt cohort cannot support the registered calibration budgets and pair counts")

    filename = {"dev": "bench_pairs.csv.gz", "test": "test_units.csv.gz", "fresh": "SHEN26.csv.gz"}[split]
    output.mkdir(parents=True, exist_ok=True)
    rows.sort_values([*roster, "key"]).to_csv(output / filename, index=False, lineterminator="\n",
                                               compression={"method": "gzip", "mtime": 0})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("split", choices=["dev", "test", "fresh"])
    parser.add_argument("--output", required=True, type=Path, help="Output directory outside the repository")
    parser.add_argument("sources", nargs="+", type=Path)
    args = parser.parse_args()
    assemble(args.split, args.sources, args.output)


if __name__ == "__main__":
    main()
