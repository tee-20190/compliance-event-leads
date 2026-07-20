"""Repository-level contracts that complement the verification scripts."""

import socket
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]


def test_var_contains_only_its_tracked_policy_document() -> None:
    assert sorted(path.name for path in (ROOT / "var").iterdir()) == ["README.md"]


def test_forbidden_architecture_is_absent() -> None:
    forbidden = ("Dockerfile", "apps", "services", "infra", "terraform", "docker")
    assert [name for name in forbidden if (ROOT / name).exists()] == []


def test_ordinary_tests_cannot_open_network_socket() -> None:
    with pytest.raises(RuntimeError, match="network access is blocked"):
        socket.socket()


def test_frozen_directory_is_excluded_from_text_normalization() -> None:
    attributes = (ROOT / ".gitattributes").read_text(encoding="utf-8")
    assert "experiments/f1_backflow/preregistered/** -text" in attributes
