"""Regression lock for the preregistered analyzer bytes."""

from hashlib import sha256
from pathlib import Path


def test_v2_t14_analyzer_hash_remains_frozen() -> None:
    root = Path(__file__).resolve().parents[2]
    analyzer = (
        root / "experiments" / "f1_backflow" / "preregistered" / "v2-t14" / "analyze_audit_v3.py"
    )
    assert sha256(analyzer.read_bytes()).hexdigest() == (
        "ed6a739ca761f903f751e117ab573c4f2c5eb487e3a17c47f1e8cee1b4de62fd"
    )
