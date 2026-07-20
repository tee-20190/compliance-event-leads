"""Fail when tracked content crosses repository security or data boundaries."""

from pathlib import Path, PurePosixPath
from re import IGNORECASE, MULTILINE
from re import compile as compile_pattern
from subprocess import CalledProcessError, run

ROOT = Path(__file__).resolve().parents[1]

PROHIBITED_PREFIXES = ("f1/out/", "logs/", "logs_backup/", "migrations/")
PROHIBITED_SUFFIXES = (".db", ".parquet", ".jsonl")
PROHIBITED_BASENAMES = {".env", "dockerfile"}
PROHIBITED_DATA_NAMES = {"heartbeat.csv", "audit_opportunities_100_v3.csv"}
SQLITE_NAME = compile_pattern(r"\.sqlite(?:3)?(?:$|[-.])", IGNORECASE)
SECRET_PATTERNS = {
    "private key": compile_pattern(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "GitHub token": compile_pattern(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b"),
    "GitHub fine-grained token": compile_pattern(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    "Stripe live secret": compile_pattern(r"\bsk_live_[A-Za-z0-9]{12,}\b"),
    "AWS access key": compile_pattern(r"\bAKIA[0-9A-Z]{16}\b"),
    "assigned secret": compile_pattern(
        r"^(?:[A-Z][A-Z0-9_]*(?:TOKEN|SECRET|PASSWORD|API_KEY))\s*=\s*[^#\s].+$",
        IGNORECASE | MULTILINE,
    ),
}
USES_LINE = compile_pattern(r"^\s*-?\s*uses:\s*([^\s#]+)", MULTILINE)
FULL_SHA_PIN = compile_pattern(r"^[^@\s]+@[0-9a-fA-F]{40}$")


def tracked_files() -> list[PurePosixPath]:
    """Return tracked paths exactly as Git sees them."""
    try:
        result = run(
            ["git", "ls-files", "-z"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=False,
        )
    except CalledProcessError as error:
        raise RuntimeError("git ls-files failed; initialize the repository first") from error
    return [PurePosixPath(raw.decode("utf-8")) for raw in result.stdout.split(b"\0") if raw]


def path_errors(paths: list[PurePosixPath]) -> list[str]:
    """Check tracked path policy."""
    errors: list[str] = []
    for path in paths:
        normalized = path.as_posix()
        lowered = normalized.lower()
        if lowered.startswith("var/") and lowered != "var/readme.md":
            errors.append(f"operational file tracked under var/: {normalized}")
        if any(lowered.startswith(prefix) for prefix in PROHIBITED_PREFIXES):
            errors.append(f"prohibited operational path tracked: {normalized}")
        if lowered.endswith(PROHIBITED_SUFFIXES) or SQLITE_NAME.search(path.name):
            errors.append(f"bulk data or database file tracked: {normalized}")
        if path.name.lower().startswith(".env") and normalized != ".env.example":
            errors.append(f"prohibited environment file tracked: {normalized}")
        if path.name.lower() in PROHIBITED_BASENAMES and normalized != ".env.example":
            errors.append(f"prohibited file tracked: {normalized}")
        if path.name.lower().endswith("_state.csv") or path.name.lower() in PROHIBITED_DATA_NAMES:
            errors.append(f"prohibited operational data file tracked: {normalized}")
        if lowered.startswith("src/") and path.name.lower() in {
            "utils.py",
            "helpers.py",
            "common.py",
        }:
            errors.append(f"prohibited catch-all source module tracked: {normalized}")
        if lowered.startswith(("apps/", "services/", "infra/", "terraform/", "docker/")):
            errors.append(f"premature architecture path tracked: {normalized}")
        if lowered.startswith(".github/workflows/") and "deploy" in path.name.lower():
            errors.append(f"deployment workflow is not stage-authorized: {normalized}")
    return errors


def content_errors(paths: list[PurePosixPath]) -> list[str]:
    """Scan small tracked text files for high-confidence secret signatures."""
    errors: list[str] = []
    for path in paths:
        local_path = ROOT / Path(path.as_posix())
        if not local_path.exists() or local_path.stat().st_size > 1_000_000:
            continue
        try:
            content = local_path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for label, pattern in SECRET_PATTERNS.items():
            if pattern.search(content):
                errors.append(f"possible {label} in {path.as_posix()}")
        if path.as_posix().startswith(".github/workflows/"):
            if "permissions:\n  contents: read" not in content:
                errors.append(f"workflow lacks explicit read-only contents permission: {path}")
            for reference in USES_LINE.findall(content):
                if FULL_SHA_PIN.fullmatch(reference) is None:
                    errors.append(
                        f"GitHub Action is not pinned to a full SHA in {path}: {reference}"
                    )
    return errors


def verify() -> list[str]:
    """Return every hygiene error found in tracked paths and contents."""
    paths = tracked_files()
    return path_errors(paths) + content_errors(paths)


def main() -> int:
    """Print policy violations and return nonzero when any are found."""
    errors = verify()
    if errors:
        print("Repository hygiene verification failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Repository hygiene verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
