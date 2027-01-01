# SPDX-License-Identifier: GPL-3.0-only
"""Thread pinning before numerical imports and the additive numerical-environment receipt record."""

import ast
from copy import deepcopy
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest
from jsonschema import Draft202012Validator

from opal_bench import numerical_env
from submissions.validate_submission import validate_numerical_environment, validate_schema
from tools.audit_benchmark import audit_receipts
from tracks.governance import ROOT, TRACKS, read_json

NUMERICAL = {"numpy", "scipy", "pandas", "sklearn", "torch", "lightgbm", "numexpr", "rdkit", "threadpoolctl"}
# Every scoring entry point and the worker processes they launch.
ENTRY_POINTS = (
    "tracks/growth/score_blind.py",
    "tracks/norman-expression/scorer.py",
    "tracks/norman-expression/audit_v1_frozen.py",
    "tracks/emeraldbay-chem/harness.py",
    "tracks/emeraldbay-chem/run_worker.py",
    "src/score.py",
    "src/external/score.py",
)
PIN_MODULES = {"opal_bench.numerical_env", "numerical_env"}


def run_child(code, **env):
    environment = {**os.environ, **env}
    environment.pop("PYTHONPATH", None)
    result = subprocess.run([sys.executable, "-c", code], cwd=ROOT, env=environment,
                            capture_output=True, text=True, timeout=120, check=True)
    return json.loads(result.stdout)


def _imports(node):
    if isinstance(node, ast.Import):
        return [alias.name for alias in node.names]
    if isinstance(node, ast.ImportFrom):
        return [("." * node.level) + (node.module or "")]
    return []


def _is_pin_call(node):
    return (isinstance(node, ast.Expr) and isinstance(node.value, ast.Call)
            and isinstance(node.value.func, ast.Name) and node.value.func.id == "pin_threads")


@pytest.mark.parametrize("relative", ENTRY_POINTS)
def test_entry_points_pin_threads_before_numerical_imports(relative):
    tree = ast.parse((ROOT / relative).read_text(encoding="utf-8"))
    for node in tree.body:
        if _is_pin_call(node):
            return
        for name in _imports(node):
            base = name.lstrip(".").split(".")[0]
            pin = name.lstrip(".") in PIN_MODULES or name.lstrip(".") == "numerical_env"
            assert pin or (base in sys.stdlib_module_names and base not in NUMERICAL), \
                f"{relative} imports {name} before pinning threads"
    pytest.fail(f"{relative} never calls pin_threads() at module level")


def test_norman_baseline_runner_imports_the_pinned_scorer_first():
    tree = ast.parse((TRACKS / "norman-expression/run_baselines.py").read_text(encoding="utf-8"))
    project = [name for node in tree.body for name in _imports(node)
               if name.split(".")[0] not in sys.stdlib_module_names]
    assert project[0] == "scorer"


def test_pin_overrides_inherited_thread_counts_before_numpy_loads():
    record = run_child(
        "import json\n"
        "from opal_bench.numerical_env import pin_threads, record\n"
        "pin_threads()\n"
        "import numpy as np\n"
        "np.linalg.svd(np.ones((64, 32)))\n"
        "print(json.dumps(record()))\n",
        OMP_NUM_THREADS="8", OPENBLAS_NUM_THREADS="8", MKL_NUM_THREADS="8",
    )
    validate_numerical_environment(record)
    assert set(record["thread_environment"].values()) == {"1"}
    assert record["pinned_before_numerical_imports"] is True
    assert record["loaded_before_pin"] == []
    pools = record["effective_threads"]["threadpools"]
    assert pools and all(pool["num_threads"] == 1 for pool in pools)
    assert all(os.sep not in (pool["library"] or "") and "/" not in (pool["library"] or "") for pool in pools)
    import numpy

    assert record["packages"]["numpy"] == numpy.__version__
    assert record["builds"]["numpy"]["blas_lapack"]["blas"]["name"]
    assert record["builds"]["numpy"]["cpu_dispatch"]["baseline"]
    assert record["python"]["version"] and record["platform"]["machine"]


def test_late_pin_caps_loaded_pools_and_is_reported():
    record = run_child(
        "import json\n"
        "import numpy\n"
        "from opal_bench.numerical_env import pin_threads, record\n"
        "pin_threads()\n"
        "print(json.dumps(record()))\n",
        OPENBLAS_NUM_THREADS="4", OMP_NUM_THREADS="4",
    )
    assert record["pinned_before_numerical_imports"] is False
    assert record["loaded_before_pin"] == ["numpy"]
    assert all(pool["num_threads"] == 1 for pool in record["effective_threads"]["threadpools"])


def test_record_marks_builds_unavailable_when_show_config_cannot_return_a_dictionary(monkeypatch):
    import numpy

    def printing_show_config():  # NumPy before 1.26 accepts no mode argument.
        print("build information")

    monkeypatch.setattr(numpy, "show_config", printing_show_config)
    record = numerical_env.record()
    assert record["builds"]["numpy"] is None
    validate_numerical_environment(record)
    assert record["effective_threads"]["threadpools"]


def test_child_environment_pins_every_thread_variable():
    child = numerical_env.child_environment({"OMP_NUM_THREADS": "8", "KEEP": "value"})
    assert child["KEEP"] == "value"
    assert {name: child[name] for name in numerical_env.THREAD_VARIABLES} == numerical_env.THREADS
    assert set(numerical_env.THREADS.values()) == {"1"}


def test_external_workers_inherit_the_shared_pin():
    from opal_bench.external import score

    assert score.THREADS is numerical_env.THREADS


def test_norman_worker_process_receives_the_pin(monkeypatch):
    spec = importlib.util.spec_from_file_location("nm_scorer_threads", TRACKS / "norman-expression/scorer.py")
    scorer = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(scorer)
    seen = {}

    def fake_run(command, env, **kwargs):
        seen.update(env)
        return subprocess.CompletedProcess(command, 0, stdout='__RESULT_JSON__{"name": "X"}\n', stderr="")

    monkeypatch.setenv("OMP_NUM_THREADS", "8")
    monkeypatch.setattr(scorer.subprocess, "run", fake_run)
    scorer.run_isolated("baselines:make_add", "dev", "X", run_loco=False, save_receipt=False)
    assert {name: seen[name] for name in numerical_env.THREAD_VARIABLES} == numerical_env.THREADS


def test_growth_cli_writes_the_environment_record(tmp_path):
    from opal_bench import score

    path = tmp_path / "environment.json"
    score._write_environment(path)
    validate_numerical_environment(read_json(path))


def test_receipt_schema_keeps_frozen_receipts_valid_and_requires_the_record_from_1_1_0():
    example = read_json(ROOT / "submissions/examples/norman_additive_example/receipt_example.json")
    record = numerical_env.record()
    validate_schema("receipt", example)
    validate_schema("receipt", {**example, "numerical_environment": record})
    validate_schema("receipt", {**example, "schema_version": "1.1.0", "numerical_environment": record})
    with pytest.raises(ValueError, match="numerical_environment"):
        validate_schema("receipt", {**example, "schema_version": "1.1.0"})
    with pytest.raises(ValueError):
        validate_schema("receipt", {**example, "schema_version": "1.2.0", "numerical_environment": record})


@pytest.mark.parametrize("path, value", [
    (("requested_threads",), 4),
    (("thread_environment", "OMP_NUM_THREADS"), 8),
    (("effective_threads", "threadpools"), [{"num_threads": 0}]),
    (("python", "version"), ""),
    (("packages", "numpy"), None),
    (("platform", "byteorder"), "middle"),
])
def test_numerical_environment_definition_rejects_incomplete_records(path, value):
    record = deepcopy(numerical_env.record())
    target = record
    for key in path[:-1]:
        target = target[key]
    target[path[-1]] = value
    with pytest.raises(ValueError, match="numerical_environment"):
        validate_numerical_environment(record)
    for key in ("platform", "builds", "effective_threads", "packages"):
        incomplete = deepcopy(numerical_env.record())
        del incomplete[key]
        with pytest.raises(ValueError, match="numerical_environment"):
            validate_numerical_environment(incomplete)


def test_frozen_track_receipts_have_no_record_and_stay_valid():
    schema = read_json(ROOT / "schemas/receipt.schema.json")
    Draft202012Validator.check_schema(schema)
    receipts = sorted(TRACKS.glob("*/receipts/*.json"))
    assert len(receipts) == 17 + 34 + 38
    without_env = [path for path in receipts if "numerical_environment" not in read_json(path)]
    with_env = [path for path in receipts if "numerical_environment" in read_json(path)]
    assert len(without_env) == 9 + 22 + 24
    assert len(with_env) == 8 + 12 + 14
    for path in with_env:
        validate_numerical_environment(read_json(path)["numerical_environment"], ROOT)


def test_audit_requires_the_record_on_new_track_receipts(tmp_path):
    shutil.copytree(TRACKS, tmp_path / "tracks")
    shutil.copytree(ROOT / "schemas", tmp_path / "schemas")
    receipts = tmp_path / "tracks/norman-expression/receipts"
    new = receipts / "NEW_ENTRANT_dev.json"
    receipt = {**read_json(receipts / "ADD_dev.json"), "name": "NEW_ENTRANT"}
    new.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    with pytest.raises(ValueError, match="lacks a numerical_environment"):
        audit_receipts(tmp_path)
    receipt["numerical_environment"] = {**numerical_env.record(), "requested_threads": 2}
    new.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    with pytest.raises(ValueError, match="numerical_environment"):
        audit_receipts(tmp_path)
    receipt["numerical_environment"] = numerical_env.record()
    new.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    audit_receipts(tmp_path)
