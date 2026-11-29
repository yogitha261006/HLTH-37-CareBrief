"""
HLTH-37 System Tests — API Endpoint Testing

Tests the FastAPI application endpoints using TestClient.
"""

import pytest
from fastapi.testclient import TestClient

from src.api.main import app

client = TestClient(app, raise_server_exceptions=False)

API_PREFIX = "/api/v1"

SAMPLE_NOTES = (
    "CHIEF COMPLAINT: Chest pain.\n"
    "HISTORY OF PRESENT ILLNESS: Patient is a 65 year old male presenting with "
    "acute onset chest pain radiating to left arm. ECG showed ST elevation in leads "
    "V1-V4 consistent with anterior STEMI. Troponin elevated at 2.5 ng/mL.\n"
    "HOSPITAL COURSE: Patient underwent emergent cardiac catheterization with stent "
    "placement to LAD. Post-procedure, patient was hemodynamically stable.\n"
    "MEDICATIONS: Aspirin 81mg daily, Clopidogrel 75mg daily, Metoprolol 25mg BID, "
    "Atorvastatin 80mg daily.\n"
    "DISCHARGE CONDITION: Stable, improved.\n"
    "FOLLOW UP: Cardiology clinic in 2 weeks."
)


@pytest.mark.system
def test_health_endpoint():
    """Health endpoint returns 200 with status healthy."""
    response = client.get(f"{API_PREFIX}/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "version" in data
    assert "timestamp" in data


@pytest.mark.system
def test_version_endpoint():
    """Version endpoint returns project info and disclaimer."""
    response = client.get(f"{API_PREFIX}/version")
    assert response.status_code == 200
    data = response.json()
    assert data["project"] == "HLTH-37"
    assert data["api_version"] == "v1"
    assert "disclaimer" in data
    assert "not for clinical decision-making" in data["disclaimer"].lower()


@pytest.mark.system
def test_analyze_endpoint():
    """Analyze endpoint processes discharge notes end-to-end."""
    response = client.post(
        f"{API_PREFIX}/analyze",
        json={"discharge_notes": SAMPLE_NOTES},
    )
    assert response.status_code == 200
    data = response.json()
    assert "hospital_course_summary" in data
    assert "patient_instructions" in data
    assert "safety_decision" in data
    assert "processing_time_ms" in data
    assert data["safety_decision"] in ["ACCEPT", "REVIEW", "ABSTAIN"]


@pytest.mark.system
def test_generate_endpoint():
    """Generate endpoint creates summary and instructions."""
    response = client.post(
        f"{API_PREFIX}/generate",
        json={"discharge_notes": SAMPLE_NOTES, "mode": "both", "baseline": "b"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "hospital_course_summary" in data or "patient_instructions" in data


@pytest.mark.system
def test_verify_endpoint():
    """Verify endpoint checks generated text against source."""
    response = client.post(
        f"{API_PREFIX}/verify",
        json={
            "generated_text": "Patient had chest pain and underwent cardiac catheterization.",
            "source_text": SAMPLE_NOTES,
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert "request_id" in data


@pytest.mark.system
def test_invalid_input_rejected():
    """API rejects discharge notes that are too short."""
    response = client.post(
        f"{API_PREFIX}/analyze",
        json={"discharge_notes": "Too short"},
    )
    assert response.status_code == 422  # Pydantic validation error


@pytest.mark.system
def test_root_endpoint():
    """Root endpoint returns project info."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "HLTH-37" in data.get("project", "")
    assert "disclaimer" in data
