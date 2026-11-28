"""Rebuild benchmark units and audit replicate noise without scoring models."""

import argparse
from hashlib import sha256
from pathlib import Path
import re
from zipfile import ZipFile

import numpy as np
import pandas as pd

from opal_bench.external.normalization import independent_log_fold_change
from opal_bench.external.score import digest, write_json


def normalize_unit(initial, final, first, second, controls, singles, doubles):
    initial, final = np.asarray(initial), np.asarray(final)
    reference = controls | singles
    present = initial.mean(axis=1) >= 20
    lfc = independent_log_fold_change(initial, final, reference)
    center = controls & present
    if center.sum() < 20:
        center = singles & present
    if not (singles & present).any():
        raise ValueError("No measured singles meet the initial coverage threshold")
    effects = pd.Series(lfc - np.median(lfc[center]))
    single_effects = effects[singles & present].groupby(first[singles & present].to_numpy()).mean()
    scale = max(-float(single_effects.quantile(0.05)), 0.1)
    mask = doubles & present
    left, right = first[mask].to_numpy(), second[mask].to_numpy()
    a, b = np.minimum(left, right), np.maximum(left, right)
    pairs = pd.DataFrame({"a": a, "b": b, "y": effects[mask].to_numpy()})
    pairs = pairs.groupby(["a", "b"], as_index=False).y.mean()
    pairs["sa"], pairs["sb"] = pairs.a.map(single_effects), pairs.b.map(single_effects)
    pairs = pairs.dropna(subset=["sa", "sb"])
    pairs[["sa", "sb", "y"]] /= scale
    if pairs.empty:
        raise ValueError("No double perturbations have both measured singles")

    replicate_mse = None
    if final.shape[1] > 1:
        replicates = []
        for end in final.T:
            lfc = independent_log_fold_change(initial, end[:, None], reference)
            contrast = (lfc[mask] - np.median(lfc[center])) / scale
            replicates.append(contrast)
        replicate_pairs = pd.DataFrame(np.column_stack(replicates), index=pd.MultiIndex.from_arrays([a, b]))
        replicate_pairs = replicate_pairs.groupby(level=[0, 1]).mean()
        scored_keys = pd.MultiIndex.from_frame(pairs[["a", "b"]])
        replicate_mse = float(replicate_pairs.loc[scored_keys].var(axis=1).mean() / final.shape[1])
    return pairs, {"pairs": len(pairs), "endpoint_replicates": final.shape[1], "noise_mse": replicate_mse,
                   "scale_c": scale}


def by_controls(first, second, control_symbols, eligible):
    left = first.isin(control_symbols)
    right = second.isin(control_symbols)
    single = (left ^ right) & eligible
    return (first.mask(single & left, second), second, left & right & eligible, single,
            ~(left | right) & first.ne(second) & eligible)


def screen_units(lab, source, design):
    if lab == "SCHEMATIC25":
        pattern = re.compile(r"(?P<line>.+)_T(?P<day>\d+)_(?P<rep>[12])")
        columns = {"target_a_id", "target_b_id", "plasmid"}
        frame = pd.read_csv(source, usecols=lambda col: col in columns or pattern.fullmatch(col))
        endpoints = {}
        for column in frame:
            match = pattern.fullmatch(column)
            if match:
                key = match["line"], match["rep"]
                endpoints[key] = max((int(match["day"]), column), endpoints.get(key, (-1, "")))
        constructs = by_controls(frame.target_a_id, frame.target_b_id, {"AAVS", "nontargeting"}, True)
        for line in sorted({line for line, _ in endpoints}):
            columns = [endpoints[line, rep][1] for rep in ("1", "2")]
            yield f"SCHEMATIC_{line}", normalize_unit(frame[["plasmid"]], frame[columns], *constructs)
    elif lab == "KLINGBEIL24":
        columns = {"gene1", "gene2"}
        frame = pd.read_excel(source, usecols=lambda col: col in columns or "reference" in col or "DT10" in col)
        eligible = frame.gene1.ne("POS_CONTROL") & frame.gene2.ne("POS_CONTROL")
        constructs = by_controls(frame.gene1, frame.gene2, {"NEG_CONTROL"}, eligible)
        for column in sorted(col for col in frame if col.endswith("_DT10")):
            line = column.removesuffix("_DT10")
            final = [column, "K562_DT10.RepB"] if line == "K562" else [column]
            initial = f"{line}_DT0 (reference)" if line in {"CORL311", "H211"} else "Average_DT0 (reference)"
            yield f"KLINGBEIL_{line}", normalize_unit(frame[[initial]], frame[final], *constructs)
    elif lab == "HAN17":
        # The paper's shared library-size term cancels when it subtracts the
        # median safe-control log ratio. Use gamma, never the fitted GI scores.
        fields = {"Gene_Pair": "pair", "GeneA γ Phenotype": "sa", "GeneB γ Phenotype": "sb",
                  "GeneAB Observed\nγ Phenotype": "y"}
        frame = pd.read_excel(source, usecols=list(fields)).rename(columns=fields)
        genes = frame.pair.str.split("__", n=1, expand=True)
        first, second = genes[0], genes[1]
        singles = pd.concat([pd.Series(frame.sa.to_numpy(), index=first),
                             pd.Series(frame.sb.to_numpy(), index=second)]).dropna()
        if singles.groupby(level=0).nunique().gt(1).any():
            raise ValueError("HAN17 single effects must agree across rows and orientations")
        singles = singles.groupby(level=0).first()
        scale = max(-float(singles.quantile(0.05)), 0.1)
        pairs = pd.DataFrame({"a": np.minimum(first, second), "b": np.maximum(first, second), "y": frame.y})
        pairs = pairs.loc[first.ne(second)].dropna(subset=["y"]).groupby(["a", "b"], as_index=False).y.mean()
        pairs["sa"], pairs["sb"] = pairs.a.map(singles), pairs.b.map(singles)
        pairs = pairs.dropna(subset=["sa", "sb"])
        pairs[["sa", "sb", "y"]] /= scale
        yield "HAN17", (pairs, {"pairs": len(pairs), "endpoint_replicates": None, "noise_mse": None, "scale_c": scale})
    elif lab == "CHYMERA20":
        plate = ("Gene.symbol1", "Gene.symbol2", "Cas9.Guide.Type", "Cpf1.Guide.Type", "Library")
        samples = {"HAP1": ("HAP1.T0", "HAP1.T18"), "RPE1": ("RPE1.T0", "RPE1.T24")}
        counts = {col for start, end in samples.values() for col in (start, *(end + rep for rep in "ABC"))}
        frame = pd.read_csv(source, sep="\t", usecols=[*plate, *sorted(counts)])
        first, second = frame["Gene.symbol1"], frame["Gene.symbol2"]
        left = frame["Cas9.Guide.Type"].eq("exonic")
        right = frame["Cpf1.Guide.Type"].eq("exonic")
        library = frame.Library.eq("Paralogs")
        single = library & (left ^ right)
        first = first.mask(single & first.eq("---"), second)
        for line, (start, end) in samples.items():
            yield f"CHYMERA20_{line}", normalize_unit(frame[[start]], frame[[end + rep for rep in "ABC"]],
                                                        first, second, ~(left | right), single, library & left & right)
    elif lab == "DEDE20":
        frame = pd.read_csv(source, sep="\t")
        genes = frame.GENE.str.split(":", expand=True).replace(r"\.\d+$", "", regex=True)
        controls = set(pd.read_excel(design[0], sheet_name=1, usecols=["Human"]).Human.dropna())
        constructs = by_controls(genes[0], genes[1], controls, True)
        for line in ("A549", "HT29", "OVCAR8"):
            end = [f"{line}.T2{rep}.Ex" for rep in "ABC"]
            yield f"DEDE20_{line}", normalize_unit(frame[["plasmid.T0.Ex"]], frame[end], *constructs)
    elif lab == "SPIDR25":
        initial = ["RPE1_d0_Rep1", "RPE1_d0_Rep2"]
        final = ["RPE1_d14_Rep1", "RPE1_d14_Rep2"]
        frame = pd.read_csv(source, sep="\t", usecols=["sg1", "sg2", *initial, *final])
        constructs = by_controls(frame.sg1.str.split("_").str[0], frame.sg2.str.split("_").str[0], {"non"}, True)
        yield "SPIDR25_RPE1", normalize_unit(frame[initial], frame[final], *constructs)
    elif lab == "IN4MER24":
        libraries = (
            ("_", {"K562": ("K562_T0", "K562_T8A", "K562_T8B"),
                   "A549": ("A549_T0", "A549_T21A_x", "A549_T21B_x")}),
            (";", {"A375": ("Plasmid_Inzolia_2CP", "A375_2CP_T21A", "A375_2CP_T21B"),
                   "MELJUSO": ("Plasmid_Inzolia_2CP", "Meljuso_2CP_T21A", "Meljuso_2CP_T21B")}),
        )
        counts = pd.read_excel(source)
        for library, (separator, units) in zip(design, libraries, strict=True):
            reagents = pd.read_excel(library, usecols=["ReagentID", "Target"])
            frame = counts.merge(reagents, left_on="CloneID", right_on="ReagentID", validate="many_to_one")
            for line, (initial, *final) in units.items():
                sampled = frame.dropna(subset=[initial, *final], how="all").reset_index(drop=True)
                targets = sampled.Target.str.split(separator)
                first, second = targets.str[0], targets.str[-1]
                controls = sampled.Target.str.fullmatch(r"INTERGENIC_SITE_\d+")
                singles = ~controls & targets.str.len().eq(1) & sampled.Target.ne("EGFP")
                doubles = targets.str.len().eq(2) & first.ne(second)
                yield f"IN4MER24_{line}", normalize_unit(sampled[[initial]], sampled[final], first, second,
                                                           controls, singles, doubles)
    elif lab == "SLC25":
        initial, final = ["input_1", "input_2"], ["week3_1", "week3_2"]
        frame = pd.read_excel(source, sheet_name="raw read counts", usecols=["gene pair", *initial, *final])
        genes = frame["gene pair"].str.split("-", n=1, expand=True)
        controls = set(pd.concat([genes[0], genes[1]]).dropna().loc[lambda s: s.str.match(r"^OR\d")])
        constructs = by_controls(genes[0], genes[1], controls, True)
        yield "SLC25_HCT116-Cas9", normalize_unit(frame[initial], frame[final], *constructs)
    elif lab == "ABBVIE25":
        lines = ("H1299", "MDAMB231")
        endpoints = {line: [f"{line}_R{rep}" for rep in range(1, 4)] for line in lines}
        plasmid = {line: [f"{line}_pDNA_R{rep}" for rep in range(1, 4)] for line in lines}
        sample_columns = [column for line in lines for column in plasmid[line] + endpoints[line]]
        frame = pd.read_csv(source, usecols=["Construct", *sample_columns])
        counts = frame[sample_columns].to_numpy(dtype=float)
        if not np.isfinite(counts).all() or (counts < 0).any() or (counts != np.floor(counts)).any():
            raise ValueError("ABBVIE25 requires original nonnegative integer read counts, not normalized abundances")
        genes = frame.Construct.str.extract(r"^([^:]+):([^:]+)$")
        if genes.isna().any().any():
            raise ValueError("ABBVIE25 construct identifiers must be GENE:GENE or include the NTC control")
        constructs = by_controls(genes[0], genes[1], {"NTC"}, True)
        for line in lines:
            yield f"ABBVIE25_{line}", normalize_unit(frame[plasmid[line]], frame[endpoints[line]], *constructs)
    elif lab == "HARLE25":
        annotations = {"targetA", "targetB", "guide_type", "singles_target_gene", "control_mean"}
        frame = pd.read_excel(source, sheet_name="Table S3", header=4,
                              usecols=lambda col: col in annotations or re.search(r" R\d$", col))
        guides = frame.guide_type
        controls = guides.eq("safe_targeting|safe_targeting")
        singles = guides.isin(["gene|safe_targeting", "safe_targeting|gene"])
        doubles = guides.eq("gene|gene") & frame.targetA.ne(frame.targetB)
        first = frame.targetA.mask(singles, frame.singles_target_gene)
        lines = sorted({col.rsplit(" ", 1)[0] for col in frame if col not in annotations})
        for line in lines:
            final = [col for col in frame if col.rsplit(" ", 1)[0] == line and col not in annotations]
            yield f"HARLE25_{line}", normalize_unit(frame[["control_mean"]], frame[final],
                                                       first, frame.targetB, controls, singles, doubles)
    elif lab == "DU17":
        initial = ["day0_r1", "day0_r2"]
        final = [f"day16_r{index}" for index in range(1, 9)]
        samples = []
        with ZipFile(source) as archive:
            for name in initial + final:
                with archive.open(f"Supplementary_Dataset_3/{name}.txt") as member:
                    count = "count" if name in initial else "dox+"
                    frame = pd.read_csv(member, sep="\t", usecols=["pair", count])
                    samples.append(frame.groupby("pair")[count].sum().rename(name))
        counts = pd.concat(samples, axis=1).fillna(0)
        targets = counts.index.to_series().str.split(":", expand=True).reset_index(drop=True)
        eligible = ~(targets[0].str.contains("_PC_") | targets[1].str.contains("_PC_"))
        targets = targets.replace(r"_\d+$", "", regex=True)
        constructs = by_controls(targets[0], targets[1], {"LC"}, eligible)
        yield "DU17_HEK293", normalize_unit(counts[initial], counts[final], *constructs)


def write_candidates(parts, units, source, output, audit, design=()):
    pairs = pd.concat(parts, ignore_index=True)
    pairs["key"] = pairs.a + "|" + pairs.b
    pairs = pairs[["unit", "lab", "key", "a", "b", "sa", "sb", "y", "scale_c"]].sort_values(["unit", "key"])
    pairs.to_csv(output, index=False, lineterminator="\n")
    labels = pairs[["unit", "key", "y"]].to_csv(index=False, lineterminator="\n")
    write_json(audit, {"source_sha256": digest(source), "rebuilt_label_sha256": sha256(labels.encode()).hexdigest(),
                       "design_sha256": [digest(path) for path in design], "units": units})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lab", choices=["SCHEMATIC25", "KLINGBEIL24", "HAN17", "CHYMERA20", "DEDE20", "SPIDR25",
                                       "IN4MER24", "SLC25", "HARLE25", "DU17", "ABBVIE25"])
    parser.add_argument("source", type=Path)
    parser.add_argument("--design", type=Path, nargs="+", default=[], help="DEDE20 controls or IN4MER24 designs")
    parser.add_argument("--output", type=Path, required=True, help="Write the candidate table outside the repository")
    parser.add_argument("--audit", type=Path, required=True)
    args = parser.parse_args()

    required_designs = {"DEDE20": 1, "IN4MER24": 2}.get(args.lab, 0)
    if len(args.design) != required_designs:
        parser.error(f"{args.lab} requires {required_designs} design workbooks")
    parts, units = [], {}
    for unit, (table, noise) in screen_units(args.lab, args.source, args.design):
        parts.append(table.assign(unit=unit, lab=args.lab, scale_c=noise["scale_c"]))
        units[unit] = noise
    write_candidates(parts, units, args.source, args.output, args.audit, args.design)


if __name__ == "__main__":
    main()
