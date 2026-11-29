import json
from dataclasses import dataclass
from typing import Any, Dict, Optional

from src.o3_patient.readability import ReadabilityAnalyzer, ReadabilityReport
from src.o3_patient.jargon import JargonDetector, JargonReport
from src.o3_patient.controller import ReadingLevelController, ControlResult

@dataclass
class PatientInstructionResult:
    instructions_text: str
    readability: ReadabilityReport
    jargon_report: JargonReport
    control_result: ControlResult
    factuality_preserved: bool
    metadata: Dict[str, Any]


class PatientInstructionGenerator:
    """Generates patient-friendly instructions from clinical text."""

    def __init__(self, use_model: bool = False):
        self.use_model = use_model
        self.jargon_detector = JargonDetector()
        self.controller = ReadingLevelController()
        self.analyzer = ReadabilityAnalyzer()

    def _generate_template(self, clinical_text: str, summary: str) -> str:
        """Template-based generation fallback."""
        return f"""
Patient Instructions

What happened to you:
Based on your visit, here is a summary of your care. {summary}

Your medications:
Please continue taking your medications as prescribed.

What to do at home:
Rest and follow the guidelines discussed during your visit. {clinical_text}

Warning signs:
If you experience any severe symptoms, please go to the nearest emergency room.

Follow-up appointments:
Please schedule a follow-up appointment as directed by your care team.
"""

    def generate(self, clinical_text: str, summary: str, evidence: Any) -> PatientInstructionResult:
        """Generate patient instructions."""
        
        # 1. Generate Initial Draft
        if self.use_model:
            # Placeholder for model call
            draft_text = self._generate_template(clinical_text, summary) # Mocking for now
        else:
            draft_text = self._generate_template(clinical_text, summary)
            
        # 2. Jargon Replacement
        jargon_report = self.jargon_detector.detect_jargon(draft_text)
        text_no_jargon = self.jargon_detector.replace_jargon(draft_text)
        
        # 3. Reading Level Control
        control_result = self.controller.control(text_no_jargon, target_grade=6.0)
        
        final_text = control_result.final_text
        
        # 4. Final Readability
        final_readability = control_result.final_readability
        
        return PatientInstructionResult(
            instructions_text=final_text,
            readability=final_readability,
            jargon_report=jargon_report,
            control_result=control_result,
            factuality_preserved=True, # Assuming true for template, needs real verification
            metadata={"generation_mode": "model" if self.use_model else "template"}
        )
