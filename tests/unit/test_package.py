"""Tests for the validation-stage package surface."""

from pathlib import Path

import compliance_leads
from compliance_leads.config import DEFAULT_OPERATIONAL_DIRECTORY, operational_data_root


def test_package_version_is_explicit() -> None:
    assert compliance_leads.__version__ == "0.1.0"


def test_operational_root_is_var_below_explicit_base(tmp_path: Path) -> None:
    assert operational_data_root(tmp_path) == (tmp_path / "var").resolve()
    assert Path("var") == DEFAULT_OPERATIONAL_DIRECTORY


def test_operational_root_defaults_to_current_directory(
    tmp_path: Path, monkeypatch: object
) -> None:
    monkeypatch.chdir(tmp_path)  # type: ignore[attr-defined]
    assert operational_data_root() == (tmp_path / "var").resolve()
