"""Tests for the validation-stage CLI."""

from pathlib import Path

import pytest

import compliance_leads.cli
from compliance_leads.cli import build_parser, main


def test_parser_uses_future_command_name() -> None:
    assert build_parser().prog == "cel"


def test_cli_without_command_prints_help(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([]) == 0
    assert "Compliance Event Leads validation tooling." in capsys.readouterr().out


def test_cli_version_is_available(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exit_info:
        main(["--version"])
    assert exit_info.value.code == 0
    assert capsys.readouterr().out.strip() == "cel 0.1.0"


def test_verify_frozen_delegates_to_authoritative_script(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[tuple[list[str], bool]] = []

    class SuccessfulVerification:
        returncode = 0

    def successful_verification(command: list[str], *, check: bool) -> SuccessfulVerification:
        calls.append((command, check))
        return SuccessfulVerification()

    monkeypatch.setattr(compliance_leads.cli, "run", successful_verification)
    assert main(["verify-frozen"]) == 0
    assert len(calls) == 1
    assert Path(calls[0][0][-1]).parts[-2:] == ("scripts", "verify_frozen.py")
    assert calls[0][1] is False
