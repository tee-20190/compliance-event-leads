"""Tests for the deliberately small foundation CLI."""

import pytest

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
