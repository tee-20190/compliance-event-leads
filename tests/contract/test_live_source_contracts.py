"""Read-only live schema probes, isolated from ordinary CI."""

import json
import os
from urllib.parse import urlencode
from urllib.request import Request, urlopen

import pytest

pytestmark = pytest.mark.live

SOURCES = (
    (
        "https://data.cityofnewyork.us/resource/38n4-tikp.json",
        ("ticket_number", "violation_date", "charge_1_code"),
        {"$select": "ticket_number,violation_date,charge_1_code", "$limit": "1"},
    ),
    (
        "https://data.cityofnewyork.us/resource/tesw-yqqr.json",
        ("registrationid", "boro", "housenumber", "streetname"),
        {"$select": "registrationid,boro,housenumber,streetname", "$limit": "1"},
    ),
    (
        "https://data.cityofnewyork.us/resource/43nn-pn8j.json",
        ("camis", "inspection_date", "inspection_type"),
        {"$select": "camis,inspection_date,inspection_type", "$limit": "1"},
    ),
)


@pytest.mark.skipif(
    os.environ.get("RUN_LIVE_TESTS") != "1",
    reason="set RUN_LIVE_TESTS=1 to contact read-only public sources",
)
@pytest.mark.parametrize(("base_url", "required", "parameters"), SOURCES)
def test_public_source_required_fields_are_present(
    base_url: str, required: tuple[str, ...], parameters: dict[str, str]
) -> None:
    request = Request(
        f"{base_url}?{urlencode(parameters)}",
        headers={"User-Agent": "compliance-event-leads-contract/0.1"},
    )
    with urlopen(request, timeout=30) as response:
        payload = json.loads(response.read().decode("utf-8"))
    assert isinstance(payload, list) and payload
    assert set(required) <= set(payload[0])
