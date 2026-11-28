"""Regenerate the published comparison from the files in the checkout."""

import subprocess
import sys
from pathlib import Path


def test_reproduce_external_leaderboard(tmp_path):
    root = Path(__file__).resolve().parents[1]
    subprocess.run([sys.executable, "-m", "tools.reproduce_external_report", "--output", str(tmp_path)],
                   cwd=root, check=True)
    for name in ("LEADERBOARD.md", "EXTERNAL.md", "external-results.json"):
        expected = (root / "leaderboard" / name).read_text(encoding="utf-8")
        assert (tmp_path / name).read_text(encoding="utf-8") == expected, name
