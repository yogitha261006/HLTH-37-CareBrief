from dataclasses import dataclass, field
from typing import Dict, List, Any

@dataclass
class O2Result:
    record_id: str
    summary: str
    reference_summary: str  # ground truth if available
    evidence_ids: List[str]
    evidence_texts: Dict[str, str]
    model_name: str
    model_version: str
    baseline: str  # 'a' or 'b'
    config: Dict[str, Any]
    latency_ms: float
    timestamp: str
    seed: int
