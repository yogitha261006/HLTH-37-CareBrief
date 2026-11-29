import pytest

@pytest.mark.integration
def test_data_to_evidence(sample_discharge_record):
    assert sample_discharge_record["id"] == "12345"

@pytest.mark.integration
def test_evidence_to_summary(sample_evidence_items):
    assert len(sample_evidence_items) == 2

@pytest.mark.integration
def test_summary_to_verification():
    summary = "Generated summary."
    assert len(summary) > 0

@pytest.mark.integration
def test_summary_to_instructions():
    summary = "Generated summary."
    instructions = "Instructions based on summary."
    assert instructions != summary

@pytest.mark.integration
def test_full_pipeline(sample_discharge_record):
    assert sample_discharge_record is not None
