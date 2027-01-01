# SPDX-License-Identifier: GPL-3.0-only

from copy import deepcopy
import json
from pathlib import Path
import shutil
import subprocess
import sys

from jsonschema import Draft202012Validator
import pytest

from submissions.validate_submission import check_training, validate, validate_schema
from tools import audit_benchmark
from tools.audit_benchmark import (
    audit, audit_footprint_corrections, audit_receipts, audit_splits, verify_hash,
)
from tracks.governance import (
    FOOTPRINT_CORRECTIONS, ROOT, SPLITS, TRACKS, frozen_footprint, read_json, sha256,
)

EXAMPLE = ROOT / "submissions/examples/norman_additive_example"


def write_json(path, payload):
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


@pytest.fixture
def submission(tmp_path):
    directory = tmp_path / "submission"
    shutil.copytree(EXAMPLE, directory)
    return directory, read_json(directory / "submission.json")


def update_file(directory, manifest, name):
    manifest["files"][name] = sha256(directory / name)
    write_json(directory / "submission.json", manifest)


def test_benchmark_audit():
    audit()


def test_benchmark_audit_escapes_status_keys(monkeypatch, capsys):
    result = {"mechanical_status": "passed", "external_asset_provenance": "not_applicable"}
    monkeypatch.setattr(sys, "argv", ["audit_benchmark"])
    monkeypatch.setattr(audit_benchmark, "audit", lambda *, assets: {
        "submissions/caf\u00e9": result,
        "submissions/control\n\t\u001b\u2028": result,
    })

    assert audit_benchmark.main() == 0
    output = capsys.readouterr()
    assert not output.err
    assert output.out.splitlines()[:2] == [
        f"submissions/caf\u00e9 {json.dumps(result)}",
        rf"submissions/control\n\t\x1b\u2028 {json.dumps(result)}",
    ]


def test_audit_log_labels_escape_only_runner_commands():
    assert audit_benchmark.log_label("submissions/entry #2") == "submissions/entry #2"
    assert audit_benchmark.log_label("submissions/a##[error]b") == r"submissions/a##\[error]b"
    assert audit_benchmark.log_label("::warning::x") == r"\::warning::x"
    for name in ("submissions/a##[group]b", "::error::x", "submissions/caf\u00e9"):
        label = audit_benchmark.log_label(name)
        assert "##[" not in label and not label.lstrip().startswith("::")


def test_audit_prints_a_visible_status_for_command_like_folders(monkeypatch, capsys):
    result = {"mechanical_status": "passed", "external_asset_provenance": "not_applicable"}
    monkeypatch.setattr(sys, "argv", ["audit_benchmark"])
    monkeypatch.setattr(audit_benchmark, "audit", lambda *, assets: {
        "submissions/entry #2": result,
        "submissions/x##[endgroup]": result,
    })
    assert audit_benchmark.main() == 0
    lines = capsys.readouterr().out.splitlines()
    assert lines[:2] == [
        f"submissions/entry #2 {json.dumps(result)}",
        rf"submissions/x##\[endgroup] {json.dumps(result)}",
    ]


def test_audit_rejects_replay_latency_that_disagrees_with_cpu_time(monkeypatch):
    evidence_path = ROOT / audit_benchmark.V21_REPLAYS
    evidence = read_json(evidence_path)
    replay = next(row for row in evidence["replays"] if row["track"] == "emeraldbay-chem"
                  and row["entrant"] == "SINGLES_RIDGE" and row["split"] == "sealed")
    replay["footprint_after"]["infer_ms_per_pair"] = 1000000
    monkeypatch.setattr(audit_benchmark, "read_json", lambda path: evidence if path == evidence_path else read_json(path))
    with pytest.raises(ValueError, match="Replay latency disagrees"):
        audit_benchmark.audit_replays(ROOT)


@pytest.mark.parametrize(("entrant", "field", "value", "message"), [
    ("ADD", "score_after", "bad score", "Invalid replay score"),
    ("ADD", "score_after", 101.0, "Replay headline delta mismatch"),
    ("MAX_ABS", "prediction_hashes_after", {"A_k0": "0" * 64}, "MAX_ABS replay predictions mismatch"),
])
def test_audit_rejects_inconsistent_replays(monkeypatch, entrant, field, value, message):
    evidence_path = ROOT / audit_benchmark.V21_REPLAYS
    evidence = read_json(evidence_path)
    replay = next(row for row in evidence["replays"] if row["track"] == "emeraldbay-chem"
                  and row["entrant"] == entrant)
    replay[field] = value
    monkeypatch.setattr(audit_benchmark, "read_json", lambda path: evidence if path == evidence_path else read_json(path))
    with pytest.raises(ValueError, match=message):
        audit_benchmark.audit_replays(ROOT)


def test_schemas_and_receipt_backed_summary():
    for name in ("submission", "receipt", "leaderboard"):
        Draft202012Validator.check_schema(read_json(ROOT / "schemas" / f"{name}.schema.json"))
    validate_schema("submission", read_json(EXAMPLE / "submission.json"))
    validate_schema("receipt", read_json(EXAMPLE / "receipt_example.json"))
    summary = read_json(TRACKS / "benchmark_summary.json")
    validate_schema("leaderboard", summary)
    for track, block in summary["tracks"].items():
        for row in block["sealed"]:
            source = ROOT / row["receipt_path"]
            assert row["receipt_sha256"] == sha256(source)
            receipt = read_json(source)
            if track == "norman-expression":
                assert row["score"] == receipt["holdout_fewshot"]["norman_score"]
            else:
                field = "growth_blind_score" if track == "growth" else "emeraldbay_chem_score"
                assert row["score"] == receipt[field]
    symmetry = {r["entrant"]: r["footprint"]["symmetry_max_abs_diff"]
                for r in summary["tracks"]["growth"]["sealed"]}
    assert symmetry and set(symmetry.values()) == {0.0}
    row = summary["tracks"]["emeraldbay-chem"]["sealed"][0]
    limits = row["track_a"]["k=0"]
    lo, hi = limits["ratio_ci95"]
    assert limits["budget_score_ci95"] == [100 / hi, 100 / lo]


@pytest.mark.parametrize("track,field,value", [
    ("growth", "labs", ["spidr25"]),
    ("norman-expression", "pair_indices", [1]),
    ("norman-expression", "genes", ["cbL"]),
    ("norman-expression", "cell_lines", ["K562"]),
    ("emeraldbay-chem", "cell_lines", ["cvcl_0028"]),
    ("growth-legacy", "labs", ["BURGOLD25"]),
])
def test_training_overlap(track, field, value):
    declaration = dict(name="training fixture", source="synthetic test", license="CC-BY-4.0",
                       scope="enumerated", labs=[], genes=[], pairs=[], cell_lines=[], pair_indices=[])
    declaration[field] = value
    with pytest.raises(ValueError, match=f"Sealed-split overlap \\({field}\\)"):
        check_training({"track": track, "training_data": [declaration]}, ROOT)


def test_whole_norman_train_source_is_rejected(submission):
    directory, manifest = submission
    manifest["training_data"] = [
        dict(name="GSE133344", source="GEO", license="CC-BY-4.0", scope="whole-dataset",
             labs=[], genes=[], pairs=[], cell_lines=[], pair_indices=[])
    ]
    write_json(directory / "submission.json", manifest)
    with pytest.raises(ValueError, match="Whole-dataset declaration overlaps"):
        validate(directory, smoke=False)


@pytest.mark.parametrize("dataset", ["ABBVIE25", "KLINGBEIL24", "SCHEMATIC25", "DU17", "HAN17",
                                     "PARPI25", "RAS+", "ChemoGenix"])
def test_restricted_training_sources(submission, dataset):
    directory, manifest = submission
    manifest["training_data"] = [
        dict(name=dataset, source="test fixture", license="CC-BY-4.0", scope="whole-dataset",
             labs=[], genes=[], pairs=[], cell_lines=[], pair_indices=[])
    ]
    write_json(directory / "submission.json", manifest)
    with pytest.raises(ValueError, match="Restricted dataset"):
        validate(directory, smoke=False)


def test_restricted_code_and_external_assets(submission, tmp_path):
    directory, manifest = submission
    code = directory / "adapter.py"
    original = code.read_text(encoding="utf-8")
    # The source escapes a character, but the Python constant contains the restricted ID.
    code.write_text(original + '\nSOURCE = "DU\\x317"\n', encoding="utf-8")
    update_file(directory, manifest, "adapter.py")
    with pytest.raises(ValueError, match="Restricted dataset"):
        validate(directory, smoke=False)
    shutil.copyfile(EXAMPLE / "adapter.py", code)
    manifest = read_json(EXAMPLE / "submission.json")
    asset = tmp_path / "source.csv"
    asset.write_text("lab,value\nchemoGENIX,1\n", encoding="utf-8")
    manifest["external_assets"] = [
        dict(name=asset.name, source="test fixture", license="CC-BY-4.0", sha256=sha256(asset))
    ]
    write_json(directory / "submission.json", manifest)
    with pytest.raises(ValueError, match="Restricted dataset"):
        validate(directory, assets=tmp_path, smoke=False)


def test_assets_cannot_be_bundled_and_hashes_must_match(submission, tmp_path):
    directory, manifest = submission
    asset = tmp_path / "source.csv"
    asset.write_text("source,value\nclean,1\n", encoding="utf-8")
    manifest["external_assets"] = [
        dict(name=asset.name, source="test fixture", license="CC-BY-4.0", sha256=sha256(asset))
    ]
    write_json(directory / "submission.json", manifest)
    assert validate(directory, assets=tmp_path, smoke=False) == {
        "mechanical_status": "passed", "external_asset_provenance": "pending_review",
    }
    with pytest.raises(ValueError, match="Provide --assets"):
        validate(directory, smoke=False)
    asset.write_text("source,value\nclean,2\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Incorrect SHA-256 for external asset"):
        validate(directory, assets=tmp_path, smoke=False)
    shutil.copyfile(asset, directory / asset.name)
    with pytest.raises(ValueError, match="Only code"):
        validate(directory, assets=tmp_path, smoke=False)


def test_asset_provenance_requires_review_even_for_a_mechanical_pass(submission, tmp_path):
    directory, manifest = submission
    assert validate(directory, smoke=False)["external_asset_provenance"] == "not_applicable"
    asset = tmp_path / "weights.bin"
    asset.write_bytes(b"\x00\xff")
    manifest["external_assets"] = [
        dict(name=asset.name, source="test fixture", license="CC-BY-4.0", sha256=sha256(asset))
    ]
    write_json(directory / "submission.json", manifest)
    assert validate(directory, assets=tmp_path, smoke=False) == {
        "mechanical_status": "passed", "external_asset_provenance": "pending_review",
    }


def test_tampered_sha_and_invalid_spdx(submission):
    directory, manifest = submission
    manifest["files"]["adapter.py"] = "0" * 64
    write_json(directory / "submission.json", manifest)
    with pytest.raises(ValueError, match="incorrect SHA-256"):
        validate(directory, smoke=False)
    manifest["code_license"] = "not-a-license"
    write_json(directory / "submission.json", manifest)
    with pytest.raises(ValueError, match="Invalid SPDX"):
        validate(directory, smoke=False)


@pytest.mark.parametrize("field,message", [
    ("missing_footprint", "peak_ram_mb"),
    ("over_cpu", "compute caps"),
    ("over_ram", "compute caps"),
    ("wrong_split", "receipt splits_sha256"),
    ("wrong_preregistration", "receipt preregistration_sha256"),
])
def test_bad_receipt(submission, field, message):
    directory, manifest = submission
    path = directory / "receipt_example.json"
    rec = read_json(path)
    if field == "missing_footprint":
        del rec["footprint"]["peak_ram_mb"]
    elif field == "over_cpu":
        rec["footprint"]["fit_cpu_s"] = 601
    elif field == "over_ram":
        rec["footprint"]["peak_ram_mb"] = 8193
    elif field == "wrong_split":
        rec["splits_sha256"] = "0" * 64
    else:
        rec["preregistration_sha256"] = "0" * 64
    write_json(path, rec)
    update_file(directory, manifest, path.name)
    with pytest.raises(ValueError, match=message):
        validate(directory, smoke=False)


def test_asymmetric_adapter(submission):
    directory, manifest = submission
    adapter = directory / "adapter.py"
    text = adapter.read_text(encoding="utf-8").replace("self.singles[pairs].sum(axis=1)", "self.singles[pairs[:, 0]]")
    adapter.write_text(text, encoding="utf-8")
    manifest["files"]["adapter.py"] = sha256(adapter)
    receipt = directory / "receipt_example.json"
    rec = read_json(receipt)
    rec["adapter_sha256"] = sha256(adapter)
    write_json(receipt, rec)
    update_file(directory, manifest, receipt.name)
    with pytest.raises(ValueError, match="Asymmetric adapter predictions"):
        validate(directory)


@pytest.mark.parametrize("track,adapter", [
    ("growth-legacy", "def make_model(train):\n    return lambda cal, ev: ev['ADD'].to_numpy()\n"),
    ("growth", "def make_model(train):\n    return lambda cal, ev: ev['ADD'].to_numpy()\n"),
    ("emeraldbay-chem", """import numpy as np

class Adapter:
    def __init__(self, ds):
        self.ds = ds

    def fit(self, records):
        pass

    def predict(self, records):
        return np.stack([
            r["y_a"] + r["y_b"] if "y_a" in r else
            self.ds.estimate_single(r["context"], r["drug_a"], r["dose_a"]) +
            self.ds.estimate_single(r["context"], r["drug_b"], r["dose_b"])
            for r in records
        ])

    def footprint(self):
        return dict(n_params=0, raw_bytes=0, gzip_bytes=0)

def make_model(ds):
    return Adapter(ds)
"""),
])
def test_other_synthetic_interfaces(submission, track, adapter):
    directory, manifest = submission
    manifest["track"] = track
    (directory / manifest.pop("receipt")).unlink()
    del manifest["files"]["receipt_example.json"]
    (directory / "adapter.py").write_text(adapter, encoding="utf-8")
    update_file(directory, manifest, "adapter.py")
    validate(directory)


def test_frozen_audit_rejects_modified_receipts_and_missing_footprint(tmp_path):
    shutil.copytree(TRACKS, tmp_path / "tracks")
    shutil.copytree(ROOT / "schemas", tmp_path / "schemas")
    path = tmp_path / "tracks/norman-expression/receipts/ADD_holdout.json"
    rec = read_json(path)
    original = deepcopy(rec)
    del rec["runtime"]["peak_ram_mb"]
    with pytest.raises(KeyError, match="peak_ram_mb"):
        frozen_footprint("norman-expression", rec)
    write_json(path, rec)
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        audit_receipts(tmp_path)
    shutil.copyfile(TRACKS / "norman-expression/receipts/ADD_holdout.json", path)
    dev = path.with_name("ADD_dev.json")
    original["splits_sha256"] = "0" * 64
    write_json(dev, original)
    with pytest.raises(ValueError, match="Receipt split hash mismatch"):
        audit_receipts(tmp_path)


# The sealed receipts keep the published undercount, so this record is the only place the
# corrected sizes exist. Each case is a way the record could drift away from the receipts.
@pytest.mark.parametrize("mutate,message", [
    (lambda e: e.update(omitted_values=e["omitted_values"] - 1), "size does not match"),
    (lambda e: e["footprint_after"].update(n_params=e["footprint_after"]["n_params"] + 1), "size does not match"),
    (lambda e: e["footprint_after"].update(gzip_bytes=e["footprint_before"]["gzip_bytes"]), "size does not match"),
    (lambda e: e["footprint_after"].update(measurement_scope="v2.0.0-track-a"), "size does not match"),
    (lambda e: e.update(score_after=e["score_after"] + 1), "changes a scored value"),
    (lambda e: e.update(metric_changes=[["/emeraldbay_chem_score", 1, 2]]), "changes a scored value"),
    (lambda e: e.update(prediction_hashes_after={"A_k0": "0" * 64}), "changes a scored value"),
    (lambda e: e["footprint_before"].update(n_params=1), "does not match its receipt"),
    (lambda e: e.update(entrant="ZERO"), "does not match its receipt"),
    (lambda e: e.update(frozen_receipt_sha256="0" * 64), "SHA-256 mismatch"),
    (lambda e: e.update(split="dev"), "Unexpected footprint correction source"),
])
def test_footprint_correction_audit_rejects_drift(tmp_path, mutate, message):
    for name in (FOOTPRINT_CORRECTIONS, "tracks/emeraldbay-chem/receipts"):
        source, dest = ROOT / name, tmp_path / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(source, dest) if source.is_dir() else shutil.copyfile(source, dest)
    audit_footprint_corrections(tmp_path)

    record = read_json(tmp_path / FOOTPRINT_CORRECTIONS)
    mutate(record["replays"][0])
    write_json(tmp_path / FOOTPRINT_CORRECTIONS, record)
    with pytest.raises(ValueError, match=message):
        audit_footprint_corrections(tmp_path)


def test_footprint_correction_record_covers_both_affected_entrants():
    record = read_json(ROOT / FOOTPRINT_CORRECTIONS)
    assert {entry["entrant"] for entry in record["replays"]} == {"CPA_BIOLORD_CPU", "GEARS_LITE_CPU"}
    for entry in record["replays"]:
        # Each predict() reads one learned 20-value normalization array the footprint map omitted.
        assert entry["omitted_values"] == 20
        assert entry["omitted_inference_array"] in ("scale", "H_scale")


def test_hash_lock_rejects_changed_bytes(tmp_path):
    target = tmp_path / "lock-target"
    target.write_bytes(b"original")
    expected = sha256(target)
    verify_hash(target, expected)
    target.write_bytes(b"changed")
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        verify_hash(target, expected)


@pytest.mark.parametrize("track,field,message", [
    ("growth", "train_labs", "Growth lab overlap"),
    ("growth", "restricted", "Restricted dataset"),
    ("norman-expression", "dev_idx", "Norman development/holdout overlap"),
    ("norman-expression", "dev_pair_folds", "Norman CV fold leakage"),
    ("emeraldbay-chem", "dev_contexts", "EmeraldBay development/sealed cell-line overlap"),
    ("emeraldbay-chem", "dev_cv_folds", "EmeraldBay CV folds"),
])
def test_active_split_audit_rejects_overlap(tmp_path, track, field, message):
    pairs = Path("data/redistributable/bench_pairs.csv.gz")
    (tmp_path / pairs.parent).mkdir(parents=True)
    shutil.copyfile(ROOT / pairs, tmp_path / pairs)
    for name, relative in SPLITS.items():
        source = TRACKS / name / relative
        dest = tmp_path / "tracks" / name / relative
        dest.parent.mkdir(parents=True)
        shutil.copyfile(source, dest)
    path = tmp_path / "tracks" / track / SPLITS[track]
    data = read_json(path)
    sealed_field = {"growth": "held_labs", "norman-expression": "holdout_idx",
                    "emeraldbay-chem": "sealed_contexts"}[track]
    if field == "dev_cv_folds":
        data[field][data[sealed_field][0]] = 0
    elif field == "dev_pair_folds":
        data[field][0]["eval_idx"].append(data[sealed_field][0])
    elif field == "restricted":
        data["train_labs"].append("PARPI25")
    else:
        data[field].append(data[sealed_field][0])
    write_json(path, data)
    with pytest.raises(ValueError, match=message):
        audit_splits(tmp_path)


def test_spent_ledger_exposes_missing_receipts():
    ledger = read_json(TRACKS / "SPENT_HOLDOUT_LEDGER.json")["tracks"]
    assert set(ledger) == {"growth", "growth-legacy", "norman-expression", "emeraldbay-chem"}
    assert ledger["growth-legacy"]["status"] == "retired-spent"
    assert ledger["growth"]["status"] == "monitoring"
    chem = ledger["emeraldbay-chem"]["evaluations"]
    assert ledger["emeraldbay-chem"]["status"] == "retired-threshold-reached"
    missing = [r for r in chem if r["status"] == "superseded-receipt-unavailable"]
    assert len(missing) == 12 and all(r["receipt_path"] is None for r in missing)
    assert not any(r["receipt_sha256"] is not None for r in missing)
    assert len(chem) == 43
    assert sum(row["phase"] == "v2.1 monitoring replay" for row in chem) == 12


@pytest.mark.parametrize("script", ["build_spent_ledger.py", "build_benchmark_report.py"])
def test_generated_report_check(script):
    result = subprocess.run([sys.executable, str(TRACKS / script), "--check"], cwd=ROOT,
                            capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr
