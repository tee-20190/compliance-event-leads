"""Foundation-stage contract tests."""

from pathlib import Path


def test_no_stage_b_application_service_is_implemented() -> None:
    application = Path(__file__).resolve().parents[3] / "src" / "compliance_leads" / "application"
    forbidden_classes = {
        "CreateDeliveryBatch",
        "GenerateCandidateOpportunities",
        "RecordBuyerGrade",
        "ReplaceInvalidDeliveryItem",
    }
    contents = "\n".join(path.read_text(encoding="utf-8") for path in application.glob("*.py"))
    assert not any(f"class {name}" in contents for name in forbidden_classes)
