"""Exact spelling locks for the frozen v2-t14 vocabulary."""

from enum import StrEnum

import pytest

from compliance_leads.domain.enums import (
    ChargeFamily,
    ComplianceStatus,
    ContactConfidence,
    ContactRole,
    DistinctEventConfidence,
    HearingStatus,
    OpportunityComplexity,
)


@pytest.mark.parametrize(
    ("enum_type", "expected"),
    [
        (ChargeFamily, ("AW51", "AW52", "MIXED")),
        (
            HearingStatus,
            (
                "NEW ISSUANCE",
                "RESCHEDULED",
                "DEFAULTED",
                "HEARING COMPLETED",
                "PAID IN FULL",
            ),
        ),
        (ComplianceStatus, ("Penalty Due", "All Terms Met")),
        (ContactConfidence, ("High", "Medium", "Low")),
        (
            ContactRole,
            (
                "owner",
                "managing_agent",
                "officer",
                "property_manager",
                "general_office",
                "other",
            ),
        ),
        (OpportunityComplexity, ("Low", "Medium", "High")),
        (DistinctEventConfidence, ("High", "Medium", "Low")),
    ],
)
def test_enum_values_match_frozen_spellings(
    enum_type: type[StrEnum], expected: tuple[str, ...]
) -> None:
    assert tuple(member.value for member in enum_type) == expected
