"""Derive gene vectors from the released SCimilarity encoder input layer."""

import argparse
from pathlib import Path
import time

import numpy as np
import psutil

from opal_bench.external import score
from tools.replay_burgold import registration


def main():
    import torch

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--encoder", type=Path, required=True)
    parser.add_argument("--genes", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    receipt = args.output.with_suffix(".json")
    if args.output.suffix != ".npz" or args.output.exists() or receipt.exists():
        parser.error("Use a new .npz output path with no existing receipt")
    start = time.process_time()
    genes = args.genes.read_text(encoding="utf-8").splitlines()
    state = torch.load(args.encoder, map_location="cpu", weights_only=True)["state_dict"]
    matches = [value for value in state.values() if value.ndim == 2 and value.shape[1] == len(genes)]
    if len(matches) != 1 or len(set(genes)) != len(genes) or not all(genes):
        parser.error("Expected a unique input linear layer in the released gene order")
    vectors = matches[0].detach().T.contiguous().float().numpy()
    if not np.isfinite(vectors).all():
        parser.error("The encoder has a non-finite input weight")
    with args.output.open("xb") as output:
        np.savez(output, genes=np.asarray(genes), embedding=vectors)
    score.write_json(receipt, dict(
        source="https://zenodo.org/records/10685499", model_license="CC-BY-SA-4.0", code_license="Apache-2.0",
        registration_sha256=registration()["sha256"],
        encoder_sha256=score.digest(args.encoder), encoder_bytes=args.encoder.stat().st_size,
        gene_order_sha256=score.digest(args.genes),
        bank_sha256=score.digest(args.output), bank_bytes=args.output.stat().st_size,
        genes=len(genes), width=vectors.shape[1],
        extraction_cpu_s=time.process_time() - start, extraction_peak_ram_mib=score._peak_ram(psutil.Process()) / 2**20,
    ), exclusive=True)


if __name__ == "__main__":
    main()
