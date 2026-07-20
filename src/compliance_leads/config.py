"""Cross-platform paths for repository-local operational data."""

from pathlib import Path

DEFAULT_OPERATIONAL_DIRECTORY = Path("var")


def operational_data_root(base_directory: Path | None = None) -> Path:
    """Return the local operational-data root without creating it."""
    base = Path.cwd() if base_directory is None else base_directory
    return (base / DEFAULT_OPERATIONAL_DIRECTORY).resolve()
