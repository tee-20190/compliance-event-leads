"""Global test safety controls."""

import socket
from collections.abc import Generator
from typing import NoReturn

import pytest


@pytest.fixture(autouse=True)
def block_network(
    monkeypatch: pytest.MonkeyPatch, request: pytest.FixtureRequest
) -> Generator[None]:
    """Prevent accidental network access unless the test is explicitly marked live."""
    if request.node.get_closest_marker("live") is not None:
        yield
        return

    def denied(*_args: object, **_kwargs: object) -> NoReturn:
        raise RuntimeError("network access is blocked in ordinary tests; use the live marker")

    monkeypatch.setattr(socket, "socket", denied)
    monkeypatch.setattr(socket, "create_connection", denied)
    yield
