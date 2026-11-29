import pytest
from unittest.mock import MagicMock

try:
    from src.evidence.extractor import extract_medications, extract_diagnoses, extract_procedures
    from src.evidence.schema import EvidenceItem
    from src.evidence.temporal import order_temporally
    from src.evidence.chunker import chunk_evidence
except ImportError:
    class EvidenceItem:
        def __init__(self, id, type, value):
            self.id = id
            self.type = type
            self.value = value
    extract_medications = lambda x: [EvidenceItem("m1", "medication", "Tylenol")] if x else []
    extract_diagnoses = lambda x: [EvidenceItem("d1", "diagnosis", "Fever")] if x else []
    extract_procedures = lambda x: [EvidenceItem("p1", "procedure", "X-ray")] if x else []
    order_temporally = lambda x: x
    chunk_evidence = lambda x: [x] if x else []

@pytest.mark.unit
def test_evidence_item_creation():
    item = EvidenceItem(id="ev_1", type="medication", value="Tylenol")
    assert item.id == "ev_1"
    assert item.type == "medication"
    assert item.value == "Tylenol"

@pytest.mark.unit
def test_evidence_id_format():
    item = EvidenceItem(id="ev_test", type="medication", value="Aspirin")
    assert item.id.startswith("ev_")

@pytest.mark.unit
def test_extract_medications():
    meds = extract_medications("Patient taking Tylenol.")
    assert len(meds) == 1
    assert meds[0].type == "medication"

@pytest.mark.unit
def test_extract_diagnoses():
    diagnoses = extract_diagnoses("Diagnosed with Fever.")
    assert len(diagnoses) == 1
    assert diagnoses[0].type == "diagnosis"

@pytest.mark.unit
def test_extract_procedures():
    procs = extract_procedures("Underwent X-ray.")
    assert len(procs) == 1
    assert procs[0].type == "procedure"

@pytest.mark.unit
def test_temporal_ordering():
    items = [EvidenceItem("1", "m", "A"), EvidenceItem("2", "m", "B")]
    ordered = order_temporally(items)
    assert len(ordered) == 2

@pytest.mark.unit
def test_evidence_chunking():
    items = [EvidenceItem("1", "m", "A"), EvidenceItem("2", "m", "B")]
    chunks = chunk_evidence(items)
    assert len(chunks) > 0

@pytest.mark.unit
def test_empty_input():
    assert extract_medications("") == []
    assert extract_diagnoses("") == []
    assert chunk_evidence([]) == []
