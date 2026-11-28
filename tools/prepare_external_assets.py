"""Extract outcome-independent external inputs into a local, untracked directory."""

import argparse
import gzip
import io
from pathlib import Path
import pickle

import numpy as np
import pandas as pd
from scipy import sparse
from safetensors import safe_open

from opal_bench.embedding_heads import _hub_symbols
from opal_bench.external.score import digest, write_json

GENEFORMER_KEY = "bert.embeddings.word_embeddings.weight"


class TokenDictionaryUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        raise pickle.UnpicklingError(f"Unexpected object in the Geneformer vocabulary: {module}.{name}")


def save_bank(path, symbols, matrix):
    mapped = symbols.notna().to_numpy() & ~symbols.duplicated(keep=False).to_numpy()
    np.savez_compressed(path, genes=symbols[mapped].to_numpy(dtype=str), embedding=matrix[mapped].astype(np.float32))


def embeddings(source, output):
    hub = source / "hub"
    symbols = _hub_symbols(hub)
    for folder, name in (("genept_ada", "genept"), ("scgpt_whole_human", "scgpt-human")):
        path = hub / "embeddings" / folder
        ids = pd.read_csv(path / "genes.tsv", sep="\t").ensembl_gene_id
        with np.load(path / "embeddings.npz") as bank:
            save_bank(output / f"{name}.npz", ids.map(symbols), bank["embeddings"])
    path = source / "geneformer"
    tokens = TokenDictionaryUnpickler(io.BytesIO((path / "token_dictionary_gc104M.pkl").read_bytes())).load()
    with safe_open(path / "model.safetensors", framework="numpy") as checkpoint:
        matrix = checkpoint.get_tensor(GENEFORMER_KEY)
        ids = pd.Series(list(tokens))
        save_bank(output / "geneformer-104m.npz", ids.map(symbols), matrix[list(tokens.values())])


def string_edges(source, output):
    proteins = pd.read_csv(source / "string-info.gz", sep="\t", usecols=["#string_protein_id", "preferred_name"])
    symbols = proteins.set_index("#string_protein_id").preferred_name
    interactions = pd.read_csv(source / "string-physical.gz", sep=" ")
    interactions = interactions[interactions.combined_score >= 700]
    a, b = interactions.protein1.map(symbols), interactions.protein2.map(symbols)
    edges = pd.DataFrame({"a": np.minimum(a, b), "b": np.maximum(a, b),
                          "weight": interactions.combined_score.to_numpy() / 1000})
    edges = edges[edges.a.ne(edges.b)].dropna()
    edges = edges.groupby(["a", "b"], as_index=False).weight.max()
    edges.to_csv(output / "string.tsv.gz", sep="\t", index=False)


def go_edges(source, output):
    terms = set()
    with gzip.open(source / "goa_human.gaf.gz", "rt", encoding="utf-8") as stream:
        for line in stream:
            if not line.startswith("!"):
                fields = line.split("\t")
                if ("NOT" not in fields[3].split("|") and fields[6] in {"EXP", "IDA", "IMP", "IEP"}
                        and fields[8] == "P"):
                    terms.add((fields[2], fields[4]))
    terms = pd.DataFrame(sorted(terms), columns=["gene", "term"])
    terms.to_csv(output / "go-terms.tsv.gz", sep="\t", index=False)
    gene, genes = pd.factorize(terms.gene, sort=True)
    term, vocabulary = pd.factorize(terms.term, sort=True)
    incidence = sparse.csr_matrix((np.ones(len(terms), dtype=np.float32), (gene, term)),
                                  shape=(len(genes), len(vocabulary)))
    counts = np.asarray(incidence.sum(axis=1)).ravel()
    edges = {}
    for start in range(0, len(genes), 512):
        shared = incidence[start:start + 512] @ incidence.T
        for i in range(shared.shape[0]):
            left = start + i
            sl = slice(shared.indptr[i], shared.indptr[i + 1])
            right, n = shared.indices[sl], shared.data[sl]
            score = n / (counts[left] + counts[right] - n)
            order = np.lexsort((right, -score))
            order = order[(right[order] != left) & (score[order] >= 0.1)][:10]
            for other, weight in zip(right[order], score[order]):
                edges[tuple(sorted((genes[left], genes[other])))] = weight
    pd.DataFrame([(a, b, w) for (a, b), w in sorted(edges.items())], columns=["a", "b", "weight"]).to_csv(
        output / "go.tsv.gz", sep="\t", index=False)


def paralogs_and_complexes(source, output):
    homologies = source / "ensembl-116-homologies.tsv.gz"
    mapping = source / "hub" / "master_gene_table.csv"
    corum = source / "corum-human.tsv"
    symbols = _hub_symbols(mapping.parent)

    columns = ["gene_stable_id", "homology_gene_stable_id", "species", "homology_species", "homology_type",
               "identity", "homology_identity"]
    pairs = []
    for chunk in pd.read_csv(homologies, sep="\t", usecols=columns, chunksize=250_000):
        rows = chunk[chunk.species.eq("homo_sapiens") & chunk.homology_species.eq("homo_sapiens")
                     & chunk.homology_type.isin(("within_species_paralog", "other_paralog"))]
        a, b = rows.gene_stable_id.map(symbols), rows.homology_gene_stable_id.map(symbols)
        mapped = a.notna() & b.notna() & a.ne(b)
        pairs.append(pd.DataFrame({"a": np.minimum(a[mapped], b[mapped]), "b": np.maximum(a[mapped], b[mapped]),
                                   "identity": rows.loc[mapped, ["identity", "homology_identity"]].mean(axis=1)}))
    paralogs = pd.concat(pairs).groupby(["a", "b"], as_index=False).identity.max().dropna()
    complexes = pd.read_csv(corum, sep="\t", usecols=["complex_id", "subunits_gene_name"], dtype=str).dropna()
    complexes = complexes.assign(gene=complexes.subunits_gene_name.str.split(";")).explode("gene")
    complexes["gene"] = complexes.gene.str.strip()
    complexes = complexes.loc[complexes.gene.ne(""), ["gene", "complex_id"]].rename(columns={"complex_id": "complex"})
    complexes = complexes.drop_duplicates().sort_values(["gene", "complex"])
    if paralogs.empty or complexes.empty:
        raise ValueError("Expected human paralog and complex annotations")
    for name, table in (("paralogs", paralogs), ("corum", complexes)):
        table.to_csv(output / f"{name}.tsv.gz", sep="\t", index=False, compression={"method": "gzip", "mtime": 0})
    write_json(output / "dekegel-sources.json", {
        "source_sha256": {path.name: digest(path) for path in (homologies, mapping, corum)},
        "paralog_pairs": len(paralogs), "complex_memberships": len(complexes),
    })


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--only", choices=("embeddings", "string", "go", "dekegel"))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for name, build in (("embeddings", embeddings), ("string", string_edges), ("go", go_edges)):
        if args.only in (None, name):
            build(args.source, args.output)
    if args.only == "dekegel":
        paralogs_and_complexes(args.source, args.output)


if __name__ == "__main__":
    main()
