import hashlib
import json
from pathlib import Path
import subprocess
import sys

import pytest

from tools.collect_supplemental import validate_coverage


@pytest.mark.parametrize("changed_track", [None, "abbvie", "b", "c"])
def test_receipts_match_expected_evaluation_coverage(changed_track):
    tables = {
        "abbvie": [{"unit": "X", "variant": "k-shot", "k": k, "draw": draw}
                   for k in (5, 10, 20, 50) for draw in range(20)],
        "b": [{"lab": "X", "fold": 0, "n": 10}, {"lab": "X", "fold": 1, "n": 10}],
        "c": [{"lab": "X"}, {"lab": "Y"}],
    }
    if changed_track == "abbvie":
        tables["abbvie"][0]["draw"] = 20
    if changed_track == "b":
        tables["b"][0]["fold"] = 2
    if changed_track == "c":
        tables["c"][0]["lab"] = "Y"
    expected = ("FS_LIN5_lam", tables, {"X"}, {("X", 0): 10, ("X", 1): 10}, {"X", "Y"})
    if changed_track is None:
        validate_coverage(*expected)
    else:
        with pytest.raises(ValueError, match="receipt"):
            validate_coverage(*expected)


def test_submission_supports_only_positive_budgets(tmp_path):
    root = Path(__file__).resolve().parents[1]
    adapter = tmp_path / "adapter.py"
    adapter.write_text(
        "def make_method(train):\n"
        "    def predict(cal, ev):\n"
        "        assert set(cal.key).isdisjoint(ev.key)\n"
        "        return ev.MID.to_numpy() if len(cal) == 50 else None\n"
        "    return predict\n",
        encoding="utf-8",
    )
    manifest = json.loads((root / "submissions/template/submission.json").read_text(encoding="utf-8"))
    manifest["files"][adapter.name] = hashlib.sha256(adapter.read_bytes()).hexdigest()
    (tmp_path / "submission.json").write_text(json.dumps(manifest), encoding="utf-8")
    subprocess.run([sys.executable, "-m", "submissions.check", str(tmp_path)], cwd=root, check=True)
