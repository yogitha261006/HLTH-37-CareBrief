import time
from dataclasses import dataclass
from typing import Any, Dict

from src.o3_patient.generator import PatientInstructionGenerator
from src.o3_patient.readability import ReadabilityReport
from src.o3_patient.jargon import JargonReport
from src.o3_patient.controller import ControlResult

@dataclass
class O3Result:
    instructions: str
    readability_report: ReadabilityReport
    jargon_report: JargonReport
    control_result: ControlResult
    factuality_check: bool
    safety_status: str
    latency_ms: float
    metadata: Dict[str, Any]


class O3Pipeline:
    """End-to-end O3 Pipeline."""

    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}
        use_model = self.config.get('use_model', False)
        self.generator = PatientInstructionGenerator(use_model=use_model)

    def run(self, record: Dict[str, Any], o2_summary: str, evidence: Any) -> O3Result:
        """Run the full O3 generation pipeline."""
        start_time = time.time()
        
        clinical_text = record.get("text", "")
        
        result = self.generator.generate(clinical_text, o2_summary, evidence)
        
        end_time = time.time()
        latency_ms = (end_time - start_time) * 1000.0
        
        return O3Result(
            instructions=result.instructions_text,
            readability_report=result.readability,
            jargon_report=result.jargon_report,
            control_result=result.control_result,
            factuality_check=result.factuality_preserved,
            safety_status="SAFE" if result.factuality_preserved else "REVIEW_REQUIRED",
            latency_ms=latency_ms,
            metadata=result.metadata
        )
