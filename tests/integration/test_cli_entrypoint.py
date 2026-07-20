"""Installed-package command smoke test."""

from subprocess import run
from sys import executable


def test_module_entrypoint_reports_version() -> None:
    result = run(
        [executable, "-m", "compliance_leads.cli", "--version"],
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert result.stdout.strip() == "cel 0.1.0"
    assert result.stderr == ""
