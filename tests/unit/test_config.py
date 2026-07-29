"""Tests for validation-stage path and time configuration."""

import socket
from datetime import UTC
from pathlib import Path

import pytest

from compliance_leads.config import resolve_var_root, utc_now


def test_var_root_defaults_below_working_directory(tmp_path: Path) -> None:
    assert resolve_var_root(environment={}, working_directory=tmp_path) == (tmp_path / "var")


def test_var_root_honors_absolute_environment_path(tmp_path: Path) -> None:
    configured = tmp_path / "private-var"
    assert (
        resolve_var_root(
            environment={"CEL_VAR": str(configured)},
            working_directory=tmp_path / "ignored",
        )
        == configured
    )


def test_var_root_resolves_relative_environment_path(tmp_path: Path) -> None:
    assert resolve_var_root(
        environment={"CEL_VAR": "runtime/data"},
        working_directory=tmp_path,
    ) == (tmp_path / "runtime" / "data")


def test_utc_helper_is_timezone_aware() -> None:
    assert utc_now().tzinfo is UTC


def test_non_live_tests_cannot_create_network_connections() -> None:
    with pytest.raises(RuntimeError, match="network access is blocked"):
        socket.create_connection(("example.invalid", 443))
