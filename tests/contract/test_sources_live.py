"""Read-only live checks for the two staged Socrata source contracts."""

import json
from pathlib import Path
from urllib.request import Request, urlopen

import pytest

pytestmark = pytest.mark.live

ROOT = Path(__file__).resolve().parents[2]
MANIFESTS = (
    ROOT / "experiments" / "f1_backflow" / "manifests" / "source_queries.json",
    ROOT / "experiments" / "c6_restaurants" / "manifests" / "source_queries.json",
)


@pytest.mark.parametrize("manifest_path", MANIFESTS)
def test_socrata_metadata_contains_staged_field_contract(manifest_path: Path) -> None:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    dataset_id = manifest["dataset"].split(" ", 1)[0]
    metadata_url = f"https://data.cityofnewyork.us/api/views/{dataset_id}.json"
    request = Request(
        metadata_url,
        headers={"User-Agent": "compliance-event-leads-contract/0.1"},
    )
    with urlopen(request, timeout=30) as response:
        metadata = json.loads(response.read().decode("utf-8"))
    source_fields = {column["fieldName"] for column in metadata["columns"]}
    assert set(manifest["fields"]) <= source_fields
