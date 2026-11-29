import pytest
from pathlib import Path

@pytest.fixture
def fixture_path():
    return Path(__file__).resolve().parent.parent.parent / "data" / "fixtures" / "fixture_records.json"

@pytest.fixture
def sample_discharge_record():
    return {
        "id": "12345",
        "text": "Patient admitted with fever. Given Tylenol.",
        "metadata": {"age": 45, "gender": "M"}
    }

@pytest.fixture
def sample_sections():
    return {
        "chief_complaint": "fever",
        "medications": ["Tylenol"],
        "history": "None"
    }

@pytest.fixture
def sample_evidence_items():
    return [
        {"id": "ev_1", "type": "medication", "value": "Tylenol"},
        {"id": "ev_2", "type": "symptom", "value": "fever"}
    ]
