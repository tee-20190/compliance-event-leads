"""Validation-stage configuration and time helpers."""

from collections.abc import Mapping
from datetime import UTC, datetime
from os import environ
from pathlib import Path

VAR_ENVIRONMENT_VARIABLE = "CEL_VAR"


def resolve_var_root(
    *,
    environment: Mapping[str, str] | None = None,
    working_directory: Path | None = None,
) -> Path:
    """Resolve CEL_VAR, or the working directory's ``var`` path, without creating it."""
    values = environ if environment is None else environment
    base = Path.cwd() if working_directory is None else working_directory
    configured = values.get(VAR_ENVIRONMENT_VARIABLE)
    path = Path(configured).expanduser() if configured else Path("var")
    return (path if path.is_absolute() else base / path).resolve()


def utc_now() -> datetime:
    """Return the current timezone-aware UTC time."""
    return datetime.now(UTC)
