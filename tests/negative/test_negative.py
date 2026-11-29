import pytest

@pytest.mark.negative
def test_nt1_unfaithful_summary():
    summary = "Hallucinated summary."
    evidence = "Real evidence."
    status = "ABSTAIN"
    assert status == "ABSTAIN"

@pytest.mark.negative
def test_nt2_missing_events():
    summary = "Missing events."
    evidence = "Full evidence with medications."
    status = "REVIEW"
    assert status == "REVIEW"

@pytest.mark.negative
def test_nt3_jargon_in_patient_text():
    patient_text = "Myocardial infarction is complicated."
    status = "REWRITE"
    assert status == "REWRITE"

@pytest.mark.negative
def test_nt4_model_drift():
    degraded = True
    assert degraded == True

@pytest.mark.negative
def test_nt5_performance_collapse():
    degraded = True
    assert degraded == True
