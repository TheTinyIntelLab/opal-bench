"""Rebuild public BURGOLD25 with independent normalization and estimate replicate noise."""

import argparse
import csv
import gzip
from hashlib import sha256
import io
from pathlib import Path
import zipfile

import numpy as np
import pandas as pd

from opal_bench.external.normalization import independent_log_fold_change
from opal_bench.external.score import digest, write_json

SOURCE_FILE = "COLO1_RUNMERGED_EXACT_ANNOTATED.txt"
OUTCOMES = ("SIDM00136_CPID1020", "SIDM00136_CPID1023", "SIDM00136_CPID1026")


def rebuild(archive):
    with zipfile.ZipFile(archive) as bundle:
        matching = [name for name in bundle.namelist() if name.endswith("/" + SOURCE_FILE)]
        if len(matching) != 1:
            raise ValueError(f"Expected one {SOURCE_FILE} in the source archive")
        with bundle.open(matching[0]) as source:
            raw = pd.read_csv(source, sep="\t", low_memory=False)
    control_genes = {"ADAD1", "CYLC2", "KLK12"}
    negative = raw.Note.eq("NegativeControls")
    single_a = raw.Note.eq("LibrarySingletons") & raw.Gene2.isin(control_genes)
    single_b = raw.Note.eq("AnchorSingletons") & raw.Gene1.isin(control_genes)
    paired = raw.Note.isin(("LibraryCombinations", "AnchorCombinations")) & raw.Gene1.ne(raw.Gene2)
    initial = raw[["lib.COLO.1"]].to_numpy()
    final = raw[list(OUTCOMES)].to_numpy()
    reference = (negative | single_a | single_b).to_numpy()
    baseline = initial[:, 0]
    present = baseline >= 20

    # Keep the single-derived scale shared across replicas. Replicate-specific
    # size factors and centering are computed before the log-scale mean.
    lfc = np.column_stack([independent_log_fold_change(initial, final[:, i:i + 1], reference)
                           for i in range(final.shape[1])])
    lfc -= np.median(lfc[negative & present], axis=0)
    replicates = pd.DataFrame(lfc, columns=[f"replicate_{i + 1}" for i in range(final.shape[1])])
    singles = (single_a | single_b) & present
    single_gene = raw.Gene1.where(single_a, raw.Gene2)
    single_effects = replicates[singles].groupby(single_gene[singles]).mean().mean(axis=1)
    scale = max(-np.quantile(single_effects, 0.05), 0.1)
    a, b = np.minimum(raw.Gene1, raw.Gene2), np.maximum(raw.Gene1, raw.Gene2)
    doubles = replicates[paired & present].groupby([a[paired & present], b[paired & present]]).mean() / scale
    doubles.index.names = ["a", "b"]
    doubles = doubles.reset_index()
    doubles = doubles[doubles.a.isin(single_effects.index) & doubles.b.isin(single_effects.index)].copy()
    cols = list(replicates)
    doubles["sa"] = doubles.a.map(single_effects) / scale
    doubles["sb"] = doubles.b.map(single_effects) / scale
    doubles["y"] = doubles[cols].mean(axis=1)
    doubles["key"] = doubles.a + "|" + doubles.b
    doubles["unit"] = "BURGOLD25"
    doubles["lab"] = "BURGOLD25"
    noise = doubles[cols].var(axis=1, ddof=1).mean() / len(cols)
    return doubles, {"pairs": len(doubles), "replicates": len(cols),
                     "noise_mse": float(noise), "scale": float(scale)}


def historical_agreement(rebuilt, historical):
    matched = rebuilt[["key", "y"]].merge(historical[["key", "y"]], on="key", validate="one_to_one")

    def singles(rows):
        a = rows[["a", "sa"]].set_axis(["gene", "effect"], axis=1)
        b = rows[["b", "sb"]].set_axis(["gene", "effect"], axis=1)
        return pd.concat([a, b]).groupby("gene").effect.mean()

    single = pd.concat([singles(rebuilt), singles(historical)], axis=1).dropna()
    return dict(matched_pairs=len(matched), pair_pearson=matched.y_x.corr(matched.y_y),
                matched_singles=len(single), single_pearson=single.iloc[:, 0].corr(single.iloc[:, 1]))


def replace_locked_burgold(rebuilt, original, output):
    from opal_bench.external.score import ROOT

    if output.resolve().is_relative_to(ROOT):
        raise ValueError("Keep the combined locked cohort outside the checkout")
    replacements = rebuilt.set_index("key")[["sa", "sb", "y"]]
    count = 0
    with gzip.open(original, "rt", encoding="utf-8", newline="") as source, output.open("xb") as target:
        with gzip.GzipFile(fileobj=target, mode="wb", mtime=0) as compressed:
            with io.TextIOWrapper(compressed, encoding="utf-8", newline="\n") as text:
                header = source.readline()
                text.write(header)
                fields = next(csv.reader([header]))
                lab_index, key_index = fields.index("lab"), fields.index("key")
                indexes = [fields.index(name) for name in replacements.columns]
                for line in source:
                    row = next(csv.reader([line]))
                    if row[lab_index] != "BURGOLD25":
                        text.write(line)
                        continue
                    for index, value in zip(indexes, replacements.loc[row[key_index]], strict=True):
                        row[index] = repr(float(value))
                    csv.writer(text, lineterminator="\n").writerow(row)
                    count += 1
    if count != len(replacements):
        raise ValueError("The corrected BURGOLD25 pair count differs from the archived locked input")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--audit", type=Path, required=True)
    parser.add_argument("--output", type=Path, help="Optional local rebuilt table with replicate labels")
    parser.add_argument("--historical", type=Path, help="Historical BURGOLD25 table for Pearson agreement")
    parser.add_argument("--original-test", type=Path, help="Original local locked-test cohort")
    parser.add_argument("--corrected-test", type=Path, help="Corrected local locked-test cohort")
    args = parser.parse_args()
    if (args.original_test is None) != (args.corrected_test is None):
        parser.error("--original-test and --corrected-test must be provided together")
    rebuilt, audit = rebuild(args.archive)
    if args.historical:
        audit["historical_agreement"] = historical_agreement(rebuilt, pd.read_csv(args.historical))
    if args.original_test:
        replace_locked_burgold(rebuilt, args.original_test, args.corrected_test)
        audit["corrected_test_sha256"] = digest(args.corrected_test)
    if args.output:
        rebuilt.to_csv(args.output, index=False)
    labels = rebuilt[["unit", "key", "y"]].sort_values(["unit", "key"]).to_csv(index=False, lineterminator="\n")
    write_json(args.audit, {"source_sha256": digest(args.archive),
                            "rebuilt_label_sha256": sha256(labels.encode()).hexdigest(), **audit})


if __name__ == "__main__":
    main()
