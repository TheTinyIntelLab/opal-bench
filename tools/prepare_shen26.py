"""Rebuild the public SHEN26 cohort and audit its biological replicates."""

import argparse
from hashlib import sha256
from pathlib import Path

import numpy as np
import pandas as pd

from opal_bench.external.normalization import independent_log_fold_change
from opal_bench.external.score import digest, write_json


def rebuild(workbook, cohort):
    # Table S2 documents two biological replicates and three endpoint sequencing
    # libraries per biological replicate. Keep those levels distinct.
    raw = pd.read_excel(workbook, sheet_name="Screening_TableS2", skiprows=4, nrows=11614,
                        usecols="A:D,G:V")
    left, right = raw["Gene1 ID"], raw["Gene2 ID"]
    named_left, named_right = left.str.startswith("ENSG"), right.str.startswith("ENSG")
    kind = raw["sgRNA pair type"]
    control = kind.eq("non-gene targeting") & raw["Gene pair type"].eq("non-targeting")
    single = kind.eq("single") & (named_left ^ named_right)
    paired = kind.eq("pair") & named_left & named_right & left.ne(right)
    a, b = np.minimum(left[paired], right[paired]), np.maximum(left[paired], right[paired])
    genes = left.where(named_left, right)
    keys = ["lab", "unit", "a", "b", "key"]
    expected = pd.read_csv(cohort, usecols=keys)
    historical_sizes = expected.groupby("unit").size()
    # Only the authors' identifiers and symbols are needed from Table S3.
    mapping = pd.read_excel(workbook, sheet_name="GI_TableS3", skiprows=4, usecols="C:F").dropna()
    first, second = mapping["Gene1 symbol"].astype(str), mapping["Gene2 symbol"].astype(str)
    forward = first.lt(second)
    left_id, right_id = mapping["Gene1 ID"].astype(str), mapping["Gene2 ID"].astype(str)
    ids = pd.DataFrame({"a": first.where(forward, second), "b": second.where(forward, first),
                        "gene_a": left_id.where(forward, right_id), "gene_b": right_id.where(forward, left_id)}).drop_duplicates()
    symbols = pd.concat([pd.Series(left_id.to_numpy(), index=first), pd.Series(right_id.to_numpy(), index=second)])
    unique_ids = symbols.groupby(level=0).agg(frozenset)
    unique_ids = unique_ids[unique_ids.map(len).eq(1)].map(lambda value: next(iter(value)))
    ids = expected[["a", "b"]].drop_duplicates().merge(ids, on=["a", "b"], how="left", validate="one_to_one")
    for symbol, gene in (("a", "gene_a"), ("b", "gene_b")):
        ids[gene] = ids[gene].fillna(ids[symbol].map(unique_ids))
    ids = ids.dropna(subset=["gene_a", "gene_b"])
    ids["id_1"], ids["id_2"] = np.minimum(ids.gene_a, ids.gene_b), np.maximum(ids.gene_a, ids.gene_b)
    if ids.duplicated(["id_1", "id_2"]).any():
        raise ValueError("Historical pair keys resolve to duplicate raw pairs")
    expected = expected.merge(ids, on=["a", "b"], validate="many_to_one")
    rebuilt, audit = [], {}
    for line, day, suffix in (("HCT116", 21, ""), ("GM12878", 15, ".1")):
        initial = raw[[f"T0.rep1{suffix}", f"T0.rep2{suffix}"]].to_numpy()
        present = initial.mean(axis=1) >= 20
        lfc = np.column_stack([
            independent_log_fold_change(
                initial[:, i - 1:i], raw[[f"T{day}.rep{i}.{j}" for j in (1, 2, 3)]].to_numpy(), control | single
            ) for i in (1, 2)
        ])
        lfc -= np.median(lfc[control & present], axis=0)
        reps = ["replicate_1", "replicate_2"]
        effects = pd.DataFrame(lfc, columns=reps)
        singles = effects.loc[single & present].groupby(genes).mean().mean(axis=1)
        scale = max(-np.quantile(singles, 0.05), 0.1)
        pair_effects = effects.loc[paired & present].groupby([a.rename("id_1"), b.rename("id_2")]).mean() / scale
        unit = f"SHEN26_{line}"
        pairs = expected[expected.unit.eq(unit)].merge(pair_effects.reset_index(), on=["id_1", "id_2"],
                                                        validate="one_to_one")
        pairs["sa"], pairs["sb"] = pairs.gene_a.map(singles) / scale, pairs.gene_b.map(singles) / scale
        pairs = pairs.dropna(subset=["sa", "sb"])
        if len(pairs) != historical_sizes[unit]:
            raise ValueError(f"{unit} rebuilt {len(pairs)} pairs, expected {historical_sizes[unit]}")
        pairs["y"] = pairs[reps].mean(axis=1)
        audit[unit] = {"pairs": len(pairs), "historical_pairs": int(historical_sizes[unit]),
                       "replicates": 2, "noise_mse": float((pairs[reps[0]] - pairs[reps[1]]).pow(2).mean() / 4),
                       "scale": float(scale)}
        rebuilt.append(pairs[[*keys, "sa", "sb", "y", *reps]])
    return pd.concat(rebuilt, ignore_index=True), audit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("cohort", type=Path, help="Public cohort CSV, read only for its pair keys")
    parser.add_argument("--audit", type=Path, required=True)
    parser.add_argument("--output", type=Path, help="Optional local rebuilt table with replicate labels")
    args = parser.parse_args()
    pairs, audit = rebuild(args.workbook, args.cohort)
    if args.output:
        pairs.to_csv(args.output, index=False)
    labels = pairs[["unit", "key", "y"]].sort_values(["unit", "key"]).to_csv(index=False, lineterminator="\n")
    write_json(args.audit, {"workbook_sha256": digest(args.workbook),
                            "rebuilt_label_sha256": sha256(labels.encode()).hexdigest(), "units": audit})


if __name__ == "__main__":
    main()
