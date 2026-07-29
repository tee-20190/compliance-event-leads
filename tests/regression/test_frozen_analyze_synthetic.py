"""Golden execution proof for the preregistered v2-t14 analyzer."""

import json
from hashlib import sha256
from pathlib import Path
from shutil import copyfile
from subprocess import run
from sys import executable

ROOT = Path(__file__).resolve().parents[2]
FROZEN_ANALYZER = (
    ROOT / "experiments" / "f1_backflow" / "preregistered" / "v2-t14" / "analyze_audit_v3.py"
)
SYNTHETIC = ROOT / "experiments" / "f1_backflow" / "synthetic"
EXPECTED_ANALYZER_SHA256 = "ed6a739ca761f903f751e117ab573c4f2c5eb487e3a17c47f1e8cee1b4de62fd"


def test_v2_t14_analyzer_hash_remains_frozen() -> None:
    assert sha256(FROZEN_ANALYZER.read_bytes()).hexdigest() == EXPECTED_ANALYZER_SHA256


def test_v2_t14_analyzer_reproduces_synthetic_golden(tmp_path: Path) -> None:
    analyzer = tmp_path / FROZEN_ANALYZER.name
    output = tmp_path / "out"
    output.mkdir()
    copyfile(FROZEN_ANALYZER, analyzer)
    copyfile(SYNTHETIC / "audit_input.csv", output / "audit_opportunities_100_v3.csv")

    result = run([executable, str(analyzer)], check=False, capture_output=True, text=True)

    assert result.returncode == 0, result.stdout + result.stderr
    actual = json.loads((output / "audit_report_v3.json").read_text(encoding="utf-8"))
    expected = json.loads((SYNTHETIC / "expected_report.json").read_text(encoding="utf-8"))
    actual.pop("ran_at_utc")
    assert actual == expected
