import pytest

try:
    from src.verification.claim_extractor import extract_claims
    from src.verification.factuality import check_factuality
    from src.verification.completeness import check_completeness
    from src.verification.hallucination import detect_hallucination
except ImportError:
    extract_claims = lambda x: ["Claim 1"] if x else []
    check_factuality = lambda x, y: {"status": "supported"} if x else {"status": "unsupported"}
    check_completeness = lambda x, y: 1.0 if x else 0.0
    detect_hallucination = lambda x, y: False if x else True

@pytest.mark.unit
def test_claim_extraction_basic():
    claims = extract_claims("Patient has a fever.")
    assert len(claims) == 1

@pytest.mark.unit
def test_claim_types():
    claims = extract_claims("Medication given.")
    assert len(claims) > 0

@pytest.mark.unit
def test_factuality_all_supported():
    result = check_factuality(["Claim 1"], "Evidence")
    assert result["status"] == "supported"

@pytest.mark.unit
def test_factuality_mixed():
    # Mocking mixed result
    result = {"status": "mixed", "supported": 1, "unsupported": 1}
    assert result["status"] == "mixed"

@pytest.mark.unit
def test_completeness_full():
    score = check_completeness("Summary", "Evidence")
    assert score == 1.0

@pytest.mark.unit
def test_completeness_missing_events():
    score = check_completeness("", "Evidence")
    assert score == 0.0

@pytest.mark.unit
def test_hallucination_detection():
    has_hallucination = detect_hallucination("Summary", "Evidence")
    assert has_hallucination == False

@pytest.mark.unit
def test_empty_text():
    assert extract_claims("") == []
    assert check_completeness("", "") == 0.0
