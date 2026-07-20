"""Adapter-stage contract tests."""

from pathlib import Path


def test_no_database_or_web_framework_dependency_is_declared() -> None:
    project = Path(__file__).resolve().parents[3] / "pyproject.toml"
    content = project.read_text(encoding="utf-8").lower()
    for dependency in ("sqlalchemy", "alembic", "fastapi", "django", "streamlit"):
        assert dependency not in content
