"""Cache CellGemma outputs for the exact archived Opal-Bench cohort on CUDA."""

import argparse
import ast
from contextlib import closing
from datetime import datetime
import gzip
import hashlib
import json
from pathlib import Path
import re
import shutil
import sqlite3
import time

import numpy as np
import pandas as pd

from opal_bench.external import cellgemma, score

DEFAULT_CACHE = score.ROOT / "build" / "cellgemma"
TOKEN_RECEIPT = "cellgemma-token-inference.json"


def cohort_keys(data):
    dev, *holdouts = (
        pd.read_csv(data / name, usecols=columns)
        for name, columns in (
            ("bench_pairs.csv.gz", ["lab", "key", "a", "b"]),
            ("test_units.csv.gz", ["lab", "unit", "key", "a", "b"]),
            ("SHEN26.csv.gz", ["lab", "unit", "key", "a", "b"]),
        )
    )
    rows = pd.concat([dev.assign(unit=dev.lab), *holdouts], ignore_index=True)
    contexts = rows[["unit", "lab"]].drop_duplicates().copy()
    contexts["decoder"] = [cellgemma.decoder(unit, lab) for unit, lab in contexts.itertuples(index=False, name=None)]
    return rows.merge(contexts, on=["unit", "lab"], validate="many_to_one"), contexts


def token_bank_inputs(model_dir, registration, files):
    index = model_dir / "model.safetensors.index.json"
    vocabulary = model_dir / "tokenizer.json"
    name = score.load_json(index)["weight_map"]["model.embed_tokens.weight"]
    weights = model_dir / name
    expected = registration["protocol"]["checkpoint_sha256"][name]
    return weights, dict(cohort_files=files, registration_sha256=registration["sha256"],
                         weight_sha256=expected, index_sha256=score.digest(index),
                         tokenizer_sha256=score.digest(vocabulary))


def precompute_token_bank(model_dir, data, cache, registration, files):
    import psutil
    import torch
    from safetensors import safe_open

    weights, inputs = token_bank_inputs(model_dir, registration, files)
    if score.digest(weights) != inputs["weight_sha256"]:
        raise ValueError("CellGemma's input embedding shard checksum differs from the registration")
    receipt_path = cache / TOKEN_RECEIPT
    if receipt_path.exists():
        raise ValueError("The CellGemma token bank already has an inference receipt")
    path = cache / cellgemma.ASSET_FILES[score.CELLGEMMA[0]]
    rows, _ = cohort_keys(data)
    vocab = score.load_json(model_dir / "tokenizer.json")["model"]["vocab"]
    gene_tokens = [(gene, vocab[gene.upper()]) for gene in sorted(set(rows.a) | set(rows.b))
                   if vocab.get(gene.upper(), 0) >= 262144]
    genes, ids = zip(*gene_tokens, strict=True)
    torch.cuda.reset_peak_memory_stats()
    started, cpu_started = time.perf_counter(), time.process_time()
    with safe_open(weights, framework="pt", device="cpu") as checkpoint, torch.inference_mode():
        embeddings = checkpoint.get_tensor("model.embed_tokens.weight").to("cuda")
        values = embeddings[torch.tensor(ids, device="cuda")].float().cpu().numpy()
    np.savez(path, genes=np.asarray(genes), embedding=values)
    profile = dict(gpu_hours=(time.perf_counter() - started) / 3600,
                   peak_vram_mib=torch.cuda.max_memory_reserved() / 2**20,
                   gpu_precompute_peak_ram_mib=score._peak_ram(psutil.Process()) / 2**20,
                   gpu_precompute_cpu_s=time.process_time() - cpu_started)
    score.write_json(receipt_path, dict(inputs=inputs, sha256=score.digest(path), footprint=profile,
                                      gpu=torch.cuda.get_device_name(), torch=torch.__version__,
                                      timestamp_ist=datetime.now(score.IST).isoformat(timespec="seconds")),
                     exclusive=True)
    print(json.dumps(dict(genes=len(genes), sha256=score.digest(path), **profile)), flush=True)


def load_cuda_model(model_dir, *, offload):
    import torch
    from transformers import AutoConfig, AutoModelForCausalLM, GenerationConfig

    if not offload:
        return AutoModelForCausalLM.from_pretrained(
            model_dir, device_map={"": "cuda"}, dtype=torch.bfloat16, local_files_only=True,
        ).eval()

    from accelerate import dispatch_model, init_empty_weights

    class HostEmbedding(torch.nn.Module):
        def __init__(self, source):
            super().__init__()
            self.table = source.weight.detach()
            self.scale = source.embed_scale.to(device="cuda", dtype=self.table.dtype)

        def forward(self, token_ids):
            return self.table[token_ids.cpu()].to(token_ids.device) * self.scale

    config = AutoConfig.from_pretrained(model_dir, local_files_only=True)
    with init_empty_weights():
        model = AutoModelForCausalLM.from_config(config, dtype=torch.bfloat16).eval()
    model.generation_config = GenerationConfig.from_pretrained(model_dir, local_files_only=True)
    # Windows reserves pagefile commit for writable copy-on-write mappings.
    # All weights are frozen, so map the verified shard storage read-only.
    tensors = {}
    for path in sorted(model_dir.glob("model-*.safetensors")):
        with path.open("rb") as shard:
            header_size = int.from_bytes(shard.read(8), "little")
            header = json.loads(shard.read(header_size))
        storage = np.memmap(path, dtype=np.uint16, mode="r", offset=8 + header_size)
        for name, spec in header.items():
            if name == "__metadata__":
                continue
            if spec["dtype"] != "BF16":
                raise ValueError(f"Unexpected checkpoint dtype for {name}")
            start, end = spec["data_offsets"]
            tensors[name] = torch.from_numpy(storage[start // 2:end // 2]).view(torch.bfloat16).reshape(spec["shape"])
    incompatible = model.load_state_dict(tensors, assign=True, strict=False)
    if set(incompatible.missing_keys) != {"lm_head.weight"} or incompatible.unexpected_keys:
        raise ValueError(f"CellGemma checkpoint does not match its architecture: {incompatible}")
    model.tie_weights()
    # The per-layer embedding is roughly 6 GB. Gather only the active rows on
    # the host, and do the scaling, transformer blocks and LM head on CUDA.
    model.model.embed_tokens_per_layer = HostEmbedding(model.model.embed_tokens_per_layer)
    free, _ = torch.cuda.mem_get_info()
    tied_embedding = model.get_input_embeddings().weight
    # Keep room for decoder activations, the generation cache and Windows desktop use.
    resident_bytes = free - tied_embedding.numel() * tied_embedding.element_size() - 3072 * 2**20
    device_map = {f"model.{name}": "cuda:0" for name, _ in model.model.named_children() if name != "layers"}
    device_map["lm_head"] = "cuda:0"
    for i, layer in enumerate(model.model.layers):
        layer_bytes = sum(p.numel() * p.element_size() for p in layer.parameters())
        on_gpu = layer_bytes <= resident_bytes
        device_map[f"model.layers.{i}"] = "cuda:0" if on_gpu else "cpu"
        if on_gpu:
            resident_bytes -= layer_bytes
    return dispatch_model(model, device_map=device_map, main_device="cuda:0",
                          skip_keys=model._skip_keys_device_placement)


def precompute(model_dir, data, cache, database, *, offload, embeddings_only):
    import safetensors.torch
    import torch
    from transformers import AutoTokenizer

    from torch import nn

    class ExpressionDecoder(nn.Module):
        # Layout of the released Apache-2.0 CellGemma decoder weights.
        def __init__(self, input_dim, hidden_dims):
            super().__init__()
            width = input_dim + 1
            self.bn0 = nn.BatchNorm1d(width)
            layers = [self.bn0]
            for hidden in hidden_dims:
                layers.extend((nn.Linear(width, hidden), nn.ReLU()))
                width = hidden
            self.mlp = nn.Sequential(*layers, nn.Linear(width, 1))

        def forward(self, features, baseline):
            baseline = baseline.reshape(-1, 1)
            delta = self.mlp(torch.cat([features, baseline], dim=1))
            scale = baseline - torch.where(delta >= 0, 1e-6, -1e-6)
            return torch.where(delta > 0, delta, scale * torch.expm1((delta / scale).clamp(max=88))) + 1e-6

    device = torch.device("cuda")
    torch.manual_seed(371)
    tokenizer = AutoTokenizer.from_pretrained(model_dir, local_files_only=True)
    model = load_cuda_model(model_dir, offload=offload)
    rows, contexts = cohort_keys(data)
    genes = sorted(set(rows.a) | set(rows.b))
    kg = score.load_json(model_dir / "kg_sentences.json")
    controls = score.load_json(model_dir / "controls_sample.json")
    readme = (model_dir / "README.md").read_text(encoding="utf-8")
    preamble_literals = re.search(r"(?m)^\s*PREAMBLE = (\(.*?\n\s*\))", readme, re.DOTALL)[1]
    preamble = ast.literal_eval(preamble_literals)

    def knockdown(gene):
        symbol = gene.upper()
        return f"Gene knockdown: {kg.get(symbol, symbol).strip()}"

    with torch.inference_mode():
        embedding_paths = [cache / cellgemma.ASSET_FILES[name] for name in score.CELLGEMMA[:2]]
        existing = dict(database.execute("SELECT name, sha256 FROM embedding"))
        for path in embedding_paths:
            if path.name in existing and score.digest(path) != existing[path.name]:
                raise ValueError(f"Cached embedding changed: {path.name}")
        vocab = tokenizer.get_vocab()
        mapped = [(gene, vocab[gene.upper()]) for gene in genes if vocab.get(gene.upper(), 0) >= 262144]
        token_genes, ids = zip(*mapped, strict=True)
        weights = model.get_input_embeddings().weight
        token_bank, prompt_bank = embedding_paths
        if token_bank.name not in existing:
            np.savez(token_bank, genes=np.asarray(token_genes),
                     embedding=weights[torch.tensor(ids, device=device)].float().cpu().numpy())
            database.execute("INSERT INTO embedding VALUES (?, ?)", (token_bank.name, score.digest(token_bank)))
            database.commit()
        if prompt_bank.name not in existing:
            tokenizer.padding_side = "right"
            database.execute("CREATE TABLE IF NOT EXISTS prompt (gene TEXT PRIMARY KEY, vector BLOB NOT NULL)")
            prompts = dict(database.execute("SELECT gene, vector FROM prompt"))
            print(f"Route A: resuming from {len(prompts):,}/{len(genes):,} prompt vectors", flush=True)
            for i, gene in enumerate(genes, start=1):
                if gene not in prompts:
                    batch = tokenizer(knockdown(gene), return_tensors="pt").to(device)
                    hidden = model.model(input_ids=batch.input_ids, attention_mask=batch.attention_mask,
                                         use_cache=False).last_hidden_state.float()
                    vector = hidden.mean(1).cpu().numpy().tobytes()
                    database.execute("INSERT INTO prompt VALUES (?, ?)", (gene, vector))
                    database.commit()
                    prompts[gene] = vector
                if i % 25 == 0:
                    print(f"Route A: {i:,}/{len(genes):,} prompt vectors ready", flush=True)
            embeddings = np.stack([np.frombuffer(prompts[gene], dtype=np.float32) for gene in genes])
            np.savez(prompt_bank, genes=np.asarray(genes), embedding=embeddings)
            database.execute("INSERT INTO embedding VALUES (?, ?)", (prompt_bank.name, score.digest(prompt_bank)))
            database.commit()
        print(f"Route A embeddings ready for {len(genes):,} genes", flush=True)
        if embeddings_only:
            return None, None

        raw_name = "cellgemma-lfc.jsonl.gz"
        summaries = []
        decoders = sorted(rows.decoder.unique(), key=lambda name: (name not in controls, name))
        missing_controls = [name for name in decoders if name not in controls]
        if missing_controls:
            print(f"Route B: no matching controls for {', '.join(missing_controls)}; running available decoders first",
                  flush=True)
        with gzip.open(cache / raw_name, "xt", encoding="utf-8") as raw:
            for name in decoders:
                if name not in controls:
                    raise ValueError(f"Route B cannot complete without matching CellGemma controls for: "
                                     f"{', '.join(missing_controls)}")
                group = rows.loc[rows.decoder.eq(name)]
                print(f"Route B: generating {name} responses", flush=True)
                folder = model_dir / "decoders" / name
                decoder = ExpressionDecoder(**score.load_json(folder / "config.json")).to(device).eval()
                decoder.load_state_dict(safetensors.torch.load_file(folder / "model.safetensors"))
                control = controls[name]
                symbols = [gene.upper() for gene in control["genes"]]
                indices = {gene: i for i, gene in enumerate(symbols)}
                expression = np.asarray(control["cells"][0]["expression"], dtype=np.float32)
                delta = {gene.upper(): value for gene, value in score.load_json(folder / "mean_delta_global.json").items()}
                baseline = np.maximum(0, expression + np.asarray([delta[gene] for gene in symbols], np.float32))

                def top(values):
                    return " ".join(symbols[i] for i in np.argsort(values)[::-1][:1000] if values[i] > 0)

                suffix = f"\n\nSource: {top(expression)}\n\nMean Global prediction: {top(baseline)}\nTarget: "
                raw.write(json.dumps(dict(decoder=name, genes=symbols, expression=expression.tolist(),
                                          baseline=baseline.tolist())) + "\n")
                base = torch.as_tensor(baseline, device=device)
                end_ids = [tokenizer.eos_token_id, tokenizer.convert_tokens_to_ids("<turn|>")]

                def response(key):
                    prior = database.execute(
                        "SELECT ranked, residuals FROM response WHERE decoder = ? AND pair = ?", (name, key)
                    ).fetchone()
                    if prior is not None:
                        text, cached = prior
                        residuals = json.loads(cached)
                    else:
                        text, residuals = generate_response(key)
                        database.execute("INSERT INTO response VALUES (?, ?, ?, ?)",
                                         (name, key, text, json.dumps(residuals, allow_nan=False)))
                        database.commit()
                    raw.write(json.dumps(dict(key=key, ranked=text, residuals=residuals), allow_nan=False) + "\n")
                    predicted = baseline.copy()
                    if residuals:
                        predicted[[int(i) for i in residuals]] += np.asarray(list(residuals.values()), dtype=np.float32)
                    return predicted - expression

                def generate_response(key):
                    perturbation = "\n".join(map(knockdown, key.split("|")))
                    prompt = f"<bos><|turn>user\n{preamble}\n\n{perturbation}{suffix}<turn|>\n<|turn>model\n"
                    batch = tokenizer(prompt, add_special_tokens=False, return_tensors="pt").to(device)
                    seed = hashlib.sha256(f"371|{name}|{key}".encode()).digest()
                    torch.manual_seed(int.from_bytes(seed[:8], "big"))
                    generated = model.generate(input_ids=batch.input_ids, attention_mask=batch.attention_mask,
                                               do_sample=True, temperature=0.7, max_new_tokens=8192,
                                               eos_token_id=end_ids, pad_token_id=tokenizer.pad_token_id)
                    text = tokenizer.decode(generated[0, batch.input_ids.shape[1]:], skip_special_tokens=True)
                    up = [indices[t[1:].upper()] for t in text.split() if t.startswith("+") and t[1:].upper() in indices]
                    down = [indices[t[1:].upper()] for t in text.split() if t.startswith("-") and t[1:].upper() in indices]
                    if not (up or down):
                        return text, {}
                    features = [[sign, rank, len(up), len(down), *([0] * 7), 1]
                                for sign, ranked in ((1, up), (0, down)) for rank, _ in enumerate(ranked)]
                    values = decoder(torch.tensor(features, device=device, dtype=torch.float32),
                                     base[up + down]).flatten().tolist()
                    return text, dict(zip(up + down, values, strict=True))

                singles = {}
                for i, gene in enumerate(sorted(set(group.a) | set(group.b)), start=1):
                    singles[gene] = response(gene)
                    if i % 100 == 0:
                        print(f"{name}: {i:,} single responses ready", flush=True)
                pair_keys = group[["key", "a", "b"]].drop_duplicates().sort_values("key")
                for i, (key, a, b) in enumerate(pair_keys.itertuples(index=False, name=None), start=1):
                    pair = response(key)
                    x, y = singles[a], singles[b]
                    nx, ny = np.linalg.norm(x), np.linalg.norm(y)
                    summaries.append((name, key, min(nx, ny), max(nx, ny), np.linalg.norm(pair),
                                      np.dot(x, y) / (nx * ny) if nx and ny else 0.0,
                                      np.linalg.norm(pair - (x + y))))
                    if i % 100 == 0:
                        print(f"{name}: {i:,}/{len(pair_keys):,} pairs ready", flush=True)

    features = pd.DataFrame(summaries, columns=["decoder", "key", *cellgemma.RESPONSE_FEATURES])
    pairs = rows[["unit", "key", "decoder"]].drop_duplicates().merge(features, on=["decoder", "key"],
                                                                    validate="many_to_one")
    np.savez(cache / cellgemma.ASSET_FILES[score.CELLGEMMA[2]], unit=pairs.unit.to_numpy(dtype=str),
             key=pairs.key.to_numpy(dtype=str), features=pairs[list(cellgemma.RESPONSE_FEATURES)].to_numpy())
    torch.cuda.synchronize(device)
    artifacts = {name: score.digest(cache / name) for name in (*cellgemma.ASSET_FILES.values(), raw_name)}
    return artifacts, contexts.to_dict(orient="records")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True, help="Locally retained, exact rebuilt cohort")
    parser.add_argument("--cache", type=Path, default=DEFAULT_CACHE, help="Local directory for inference artifacts")
    parser.add_argument("--model", type=Path, help="Local pinned snapshot with a .hub-revision marker")
    parser.add_argument("--offload", action="store_true", help="Stage BF16 weights from host RAM onto CUDA")
    parser.add_argument("--resume", action="store_true", help="Resume a recorded inference attempt from local outputs")
    parser.add_argument("--smoke", action="store_true", help="Measure a synthetic CUDA forward and decoding loop")
    parser.add_argument("--tokens-only", action="store_true", help="Precompute the Route A token bank first")
    parser.add_argument("--embeddings-only", action="store_true", help="Pause after both Route A embedding banks")
    args = parser.parse_args(argv)
    files, _ = cellgemma.verify_cohort(args.data)
    registration = cellgemma.registration()
    protocol = registration["protocol"]
    cache = args.cache.resolve()
    cache.mkdir(parents=True, exist_ok=True)
    receipt = cache / "cellgemma-inference.json"
    if receipt.exists():
        parser.error("The CellGemma inference receipt already exists")
    if args.model is None and shutil.disk_usage(cache).free < protocol["checkpoint_bytes"]:
        parser.error("The checkout drive has less free space than the 15.46 GB BF16 checkpoint alone requires")

    import psutil
    import torch
    if not torch.cuda.is_available() or not torch.cuda.is_bf16_supported():
        parser.error("CellGemma precomputation requires a BF16-capable CUDA device")
    free, _ = torch.cuda.mem_get_info()
    if not args.offload and free < protocol["checkpoint_bytes"]:
        parser.error("Free CUDA memory is smaller than the BF16 checkpoint, before activations and caches")
    if args.model is not None:
        model_dir = args.model.resolve()
        if (model_dir / ".hub-revision").read_text(encoding="utf-8").strip() != protocol["revision"]:
            parser.error("The local model snapshot revision differs from the registration")
    else:
        from huggingface_hub import snapshot_download

        model_dir = Path(snapshot_download(protocol["model"], revision=protocol["revision"], cache_dir=cache / "hub"))
    if args.tokens_only:
        precompute_token_bank(model_dir, args.data, cache, registration, files)
        return

    from transformers import __version__ as transformers_version

    checkpoint = sorted(model_dir.glob("model-*.safetensors"))
    if sum(path.stat().st_size for path in checkpoint) != protocol["checkpoint_bytes"]:
        parser.error("The local checkpoint size differs from the registration")
    if {path.name: score.digest(path) for path in checkpoint} != protocol["checkpoint_sha256"]:
        parser.error("The local checkpoint checksums differ from the registration")
    if args.smoke:
        torch.cuda.reset_peak_memory_stats()
        model = load_cuda_model(model_dir, offload=args.offload)
        tokens = torch.randint(262144, 282240, (1, 2000), generator=torch.Generator().manual_seed(371)).cuda()
        torch.cuda.synchronize()
        start = time.perf_counter()
        with torch.inference_mode():
            output = model.generate(input_ids=tokens, attention_mask=torch.ones_like(tokens), do_sample=True,
                                    temperature=0.7, min_new_tokens=8, max_new_tokens=8)
        torch.cuda.synchronize()
        if output.device.type != "cuda" or output.shape != (1, 2008):
            raise RuntimeError("CellGemma smoke test did not generate eight new tokens on CUDA")
        print(json.dumps(dict(gpu=torch.cuda.get_device_name(), seconds=time.perf_counter() - start,
                              peak_vram_mib=torch.cuda.max_memory_reserved() / 2**20, tokens=8)))
        return
    attempt = cache / "cellgemma-inference-attempt.json"
    model_inputs = {path.relative_to(model_dir).as_posix(): protocol["checkpoint_sha256"][path.name]
                    if path in checkpoint else score.digest(path)
                    for path in sorted(model_dir.rglob("*")) if path.is_file()
                    and path.suffix in {".safetensors", ".json", ".md", ".jinja"}}
    runtime = dict(gpu=torch.cuda.get_device_name(), torch=torch.__version__, transformers=transformers_version,
                   host_weight_offload=args.offload, model_bytes=protocol["checkpoint_bytes"])
    inputs = dict(registration_sha256=registration["sha256"], cohort_files=files, model_inputs=model_inputs,
                  precompute_code_sha256=score.digest(Path(__file__)), runtime=runtime)
    token_receipt = cache / TOKEN_RECEIPT
    prior_token = score.load_json(token_receipt) if token_receipt.is_file() else None
    if prior_token is not None:
        _, expected_inputs = token_bank_inputs(model_dir, registration, files)
        path = cache / cellgemma.ASSET_FILES[score.CELLGEMMA[0]]
        if (prior_token["inputs"] != expected_inputs or prior_token["sha256"] != score.digest(path)
                or any(prior_token[key] != runtime[key] for key in ("gpu", "torch"))):
            parser.error("The precomputed token bank differs from the registered model, data or GPU")
        inputs["token_inference_sha256"] = score.digest(token_receipt)
    if args.resume:
        if score.load_json(attempt)["inputs"] != inputs:
            parser.error("CellGemma inference inputs changed since the first attempt")
    else:
        score.write_json(attempt, dict(inputs=inputs, timestamp_ist=datetime.now(score.IST).isoformat(timespec="seconds")),
                         exclusive=True)
    with closing(sqlite3.connect(cache / "cellgemma-progress.sqlite", timeout=0)) as database:
        database.execute("PRAGMA locking_mode = EXCLUSIVE")
        database.execute("CREATE TABLE IF NOT EXISTS embedding (name TEXT PRIMARY KEY, sha256 TEXT NOT NULL)")
        if prior_token is not None:
            database.execute("INSERT OR IGNORE INTO embedding VALUES (?, ?)", (path.name, prior_token["sha256"]))
        database.execute("CREATE TABLE IF NOT EXISTS response (decoder TEXT, pair TEXT, ranked TEXT, residuals TEXT, "
                         "PRIMARY KEY (decoder, pair))")
        database.execute("CREATE TABLE IF NOT EXISTS session (start_ist TEXT, profile TEXT)")
        session = database.execute("INSERT INTO session VALUES (?, NULL)",
                                   (datetime.now(score.IST).isoformat(timespec="seconds"),)).lastrowid
        database.commit()
        torch.cuda.reset_peak_memory_stats()
        started, cpu_started = time.perf_counter(), time.process_time()
        try:
            artifacts, decoders = precompute(model_dir, args.data, cache, database, offload=args.offload,
                                             embeddings_only=args.embeddings_only)
        finally:
            profile = dict(gpu_hours=(time.perf_counter() - started) / 3600,
                           peak_vram_mib=torch.cuda.max_memory_reserved() / 2**20,
                           gpu_precompute_peak_ram_mib=score._peak_ram(psutil.Process()) / 2**20,
                           gpu_precompute_cpu_s=time.process_time() - cpu_started)
            database.execute("UPDATE session SET profile = ? WHERE rowid = ?", (json.dumps(profile), session))
            database.commit()
        profiles = [json.loads(value) if value is not None else None for (value,) in database.execute(
            "SELECT profile FROM session ORDER BY rowid"
        )]
    footprint = {**runtime, "unmeasured_interrupted_sessions": profiles.count(None)}
    measured = [entry for entry in profiles if entry is not None]
    if prior_token is not None:
        measured.append(prior_token["footprint"])
    for key in ("gpu_hours", "gpu_precompute_cpu_s"):
        footprint[key] = sum(entry[key] for entry in measured)
    for key in ("peak_vram_mib", "gpu_precompute_peak_ram_mib"):
        footprint[key] = max(entry[key] for entry in measured)
    if args.embeddings_only:
        score.write_json(cache / "cellgemma-embeddings-inference.json", dict(inputs=inputs, footprint=footprint),
                         exclusive=True)
        return
    score.write_json(receipt, dict(registration_sha256=registration["sha256"], cohort_files=files,
                                   model_revision=protocol["revision"], model_inputs=model_inputs, artifacts=artifacts,
                                   footprint=footprint, decoders=decoders), exclusive=True)


if __name__ == "__main__":
    main()
