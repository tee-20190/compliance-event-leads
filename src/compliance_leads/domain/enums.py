"""Vocabulary mirroring frozen v2-t14 semantics.

The frozen analyzer is self-contained and never imports this maintained module.
"""

from enum import StrEnum


class ChargeFamily(StrEnum):
    """Backflow charge families and the property-level mixed representation."""

    AW51 = "AW51"
    AW52 = "AW52"
    MIXED = "MIXED"


class HearingStatus(StrEnum):
    """Observed statuses relevant to the frozen source and delivery allowlist."""

    NEW_ISSUANCE = "NEW ISSUANCE"
    RESCHEDULED = "RESCHEDULED"
    DEFAULTED = "DEFAULTED"
    HEARING_COMPLETED = "HEARING COMPLETED"
    PAID_IN_FULL = "PAID IN FULL"


class ComplianceStatus(StrEnum):
    """Observed OATH compliance-status spellings."""

    PENALTY_DUE = "Penalty Due"
    ALL_TERMS_MET = "All Terms Met"


class ContactConfidence(StrEnum):
    """Manual direct-contact confidence grades."""

    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class ContactRole(StrEnum):
    """Who a found decision-maker contact reaches."""

    OWNER = "owner"
    MANAGING_AGENT = "managing_agent"
    OFFICER = "officer"
    PROPERTY_MANAGER = "property_manager"
    GENERAL_OFFICE = "general_office"
    OTHER = "other"


class OpportunityComplexity(StrEnum):
    """Manual property-opportunity complexity grades."""

    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class DistinctEventConfidence(StrEnum):
    """Confidence that a property represents a distinct service event."""

    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"
