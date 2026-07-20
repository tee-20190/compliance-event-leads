"""Mechanical enforcement for the pure-domain dependency boundary."""

from ast import Import, ImportFrom, parse, walk
from pathlib import Path

DOMAIN = Path(__file__).resolve().parents[3] / "src" / "compliance_leads" / "domain"
FORBIDDEN_ROOTS = {
    "argparse",
    "csv",
    "django",
    "fastapi",
    "httpx",
    "os",
    "requests",
    "sqlite3",
    "stripe",
    "urllib",
}


def test_domain_does_not_import_external_boundaries() -> None:
    violations: list[str] = []
    for path in sorted(DOMAIN.glob("*.py")):
        tree = parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in walk(tree):
            if isinstance(node, Import):
                roots = {alias.name.partition(".")[0] for alias in node.names}
            elif isinstance(node, ImportFrom) and node.module:
                roots = {node.module.partition(".")[0]}
            else:
                continue
            forbidden = roots & FORBIDDEN_ROOTS
            if forbidden:
                violations.append(f"{path.name}: {', '.join(sorted(forbidden))}")
    assert violations == []
