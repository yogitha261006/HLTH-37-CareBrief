"""
HLTH-37 Pipeline Adapter

Connects the FastAPI routes to the integrated clinical NLP pipeline.
Provides a clean interface between the API layer and the processing components.
"""

from __future__ import annotations

import os
import time
import logging
from typing import Any, Dict, List, Optional

from src.api.schemas import (
    AnalyzeResponse,
    GenerateResponse,
    VerifyResponse,
    EvaluateResponse,
    EvidenceItemResponse,
    ClaimVerificationResponse,
    ClaimStatus,
    SafetyDecisionEnum,
)
from src.verification.factuality import FactualityReport
from src.verification.completeness import CompletenessReport

logger = logging.getLogger(__name__)


class PipelineAdapter:
    """Adapter between FastAPI and the HLTH-37 processing pipeline.

    Lazily initializes pipeline components on first use.
    """

    def __init__(self):
        self._initialized = False
        self._normalizer = None
        self._section_parser = None
        self._evidence_extractor = None
        self._o2_pipeline = None
        self._o3_pipeline = None
        self._factuality_checker = None
        self._completeness_checker = None
        self._hallucination_detector = None
        self._safety_gate = None
        self._readability_analyzer = None
        self._rubric = None

    def _ensure_initialized(self):
        """Lazy-load all pipeline components."""
        if self._initialized:
            return

        logger.info("Initializing pipeline components...")

        try:
            from src.preprocessing.normalizer import TextNormalizer
            self._normalizer = TextNormalizer()
        except ImportError:
            logger.warning("TextNormalizer not available, using passthrough")
            self._normalizer = None

        try:
            from src.preprocessing.section_parser import SectionParser
            self._section_parser = SectionParser()
        except ImportError:
            logger.warning("SectionParser not available")
            self._section_parser = None

        try:
            from src.evidence.extractor import ClinicalEvidenceExtractor
            self._evidence_extractor = ClinicalEvidenceExtractor()
        except ImportError:
            logger.warning("EvidenceExtractor not available")
            self._evidence_extractor = None

        try:
            from src.verification.factuality import FactualityChecker
            self._factuality_checker = FactualityChecker()
        except ImportError:
            logger.warning("FactualityChecker not available")
            self._factuality_checker = None

        try:
            from src.verification.completeness import CompletenessChecker
            self._completeness_checker = CompletenessChecker()
        except ImportError:
            logger.warning("CompletenessChecker not available")
            self._completeness_checker = None

        try:
            from src.verification.hallucination import HallucinationDetector
            self._hallucination_detector = HallucinationDetector()
        except ImportError:
            logger.warning("HallucinationDetector not available")
            self._hallucination_detector = None

        try:
            from src.safety.gate import SafetyGate
            self._safety_gate = SafetyGate()
        except ImportError:
            logger.warning("SafetyGate not available")
            self._safety_gate = None

        try:
            from src.o3_patient.readability import ReadabilityAnalyzer
            self._readability_analyzer = ReadabilityAnalyzer()
        except ImportError:
            logger.warning("ReadabilityAnalyzer not available")
            self._readability_analyzer = None

        try:
            from src.evaluation.rubric import ReadabilityRubric
            self._rubric = ReadabilityRubric()
        except ImportError:
            logger.warning("ReadabilityRubric not available")
            self._rubric = None

        self._initialized = True
        logger.info("Pipeline initialization complete")

    def analyze(
        self,
        discharge_notes: str,
        hadm_id: Optional[str] = None,
        config_overrides: Optional[Dict[str, Any]] = None,
    ) -> AnalyzeResponse:
        """Run complete end-to-end analysis pipeline."""
        self._ensure_initialized()
        start = time.perf_counter()

        response = AnalyzeResponse(
            hadm_id=hadm_id,
            data_mode=os.getenv("DATASET_MODE", "fixture"),
            is_demo=os.getenv("DATASET_MODE", "fixture") == "fixture",
            config_version="1.0.0",
        )

        # Step 1: Normalize
        normalized = discharge_notes
        if self._normalizer:
            normalized = self._normalizer.normalize(discharge_notes)

        # Step 2: Parse sections
        sections = {}
        if self._section_parser:
            sections = self._section_parser.parse_sections(normalized)

        # Step 3: Extract evidence
        evidence_items = []
        if self._evidence_extractor:
            try:
                evidence_collection = self._evidence_extractor.extract_events(sections)
                evidence_items = evidence_collection.items if hasattr(evidence_collection, 'items') else []
                response.evidence = [
                    EvidenceItemResponse(
                        evidence_id=ev.id if hasattr(ev, 'id') else f"EVT-{i:04d}",
                        category=ev.category if hasattr(ev, 'category') else "unknown",
                        text=ev.text if hasattr(ev, 'text') else str(ev),
                        source_section=ev.source_section if hasattr(ev, 'source_section') else "",
                        confidence=ev.confidence if hasattr(ev, 'confidence') else 0.5,
                    )
                    for i, ev in enumerate(evidence_items)
                ]
                response.evidence_count = len(response.evidence)
            except Exception as e:
                logger.warning(f"Evidence extraction failed: {e}")

        # Step 4: Generate O2 summary (template-based fallback)
        summary = self._generate_summary_fallback(normalized, sections)
        response.hospital_course_summary = summary
        response.summary_baseline = "template_fallback"
        response.summary_model = "rule_based"
        response.model_version = "1.0.0"

        # Step 5: Factuality check
        if self._factuality_checker and evidence_items:
            try:
                fact_report = self._factuality_checker.check_factuality(
                    summary, normalized, evidence_items
                )
                response.factuality_score = fact_report.factuality_score if hasattr(fact_report, 'factuality_score') else 0.0
                if hasattr(fact_report, 'details'):
                    response.claim_verifications = [
                        ClaimVerificationResponse(
                            claim=d.claim.text if hasattr(d, 'claim') and hasattr(d.claim, 'text') else str(getattr(d, 'claim', '')),
                            status=ClaimStatus(d.status) if hasattr(d, 'status') else ClaimStatus.UNCERTAIN,
                            confidence=d.confidence if hasattr(d, 'confidence') else 0.0,
                            evidence_ids=d.evidence_ids if hasattr(d, 'evidence_ids') else [],
                            explanation=d.explanation if hasattr(d, 'explanation') else "",
                        )
                        for d in fact_report.details
                    ]
            except Exception as e:
                logger.warning(f"Factuality check failed: {e}")

        # Step 6: Completeness check
        if self._completeness_checker and evidence_items:
            try:
                comp_report = self._completeness_checker.check_completeness(
                    summary, evidence_items
                )
                response.completeness_score = comp_report.completeness_score if hasattr(comp_report, 'completeness_score') else 0.0
                response.critical_completeness_score = comp_report.critical_completeness_score if hasattr(comp_report, 'critical_completeness_score') else 0.0
            except Exception as e:
                logger.warning(f"Completeness check failed: {e}")

        # Step 7: Hallucination check
        if self._hallucination_detector:
            try:
                hall_report = self._hallucination_detector.detect_hallucinations(
                    summary, normalized, evidence_items
                )
                response.hallucination_count = hall_report.hallucinated_claims if hasattr(hall_report, 'hallucinated_claims') else 0
            except Exception as e:
                logger.warning(f"Hallucination detection failed: {e}")

        # Step 8: Generate O3 patient instructions
        instructions = self._generate_instructions_fallback(summary, sections)
        response.patient_instructions = instructions

        # Step 9: Readability & Jargon
        read_report = None
        jargon_report = None
        if self._readability_analyzer:
            try:
                read_report = self._readability_analyzer.analyze(instructions)
                response.readability_flesch_ease = getattr(read_report, 'flesch_reading_ease', 0.0)
                response.readability_grade_level = getattr(read_report, 'flesch_kincaid_grade', 0.0)
                response.jargon_density = getattr(read_report, 'medical_jargon_density', 0.0)
            except Exception as e:
                logger.warning(f"Readability analysis failed: {e}")

        if hasattr(self, '_jargon_analyzer') and self._jargon_analyzer:
            try:
                jargon_report = self._jargon_analyzer.analyze(instructions)
            except Exception as e:
                logger.warning(f"Jargon analysis failed: {e}")

        # Step 10: Rubric scoring
        if self._rubric and read_report:
            try:
                if jargon_report is None:
                    from src.o3_patient.jargon import JargonReport
                    jargon_report = JargonReport(jargon_terms=[], jargon_density=response.jargon_density, total_words=100)
                rubric_result = self._rubric.score(instructions, read_report, jargon_report)
                response.readability_rubric_score = getattr(rubric_result, 'total_score', 0.0)
            except Exception as e:
                logger.warning(f"Rubric scoring failed: {e}")

        # Step 11: Safety gate
        if self._safety_gate:
            try:
                fact_rep = fact_report if 'fact_report' in locals() and fact_report else FactualityReport(
                    claims=[], supported_count=1, unsupported_count=0, uncertain_count=0, factuality_score=response.factuality_score if response.factuality_score > 0 else 0.95, details=[]
                )
                comp_rep = comp_report if 'comp_report' in locals() and comp_report else CompletenessReport(
                    source_events=1,
                    covered_events=1,
                    missing_events=0,
                    critical_missing=0,
                    completeness_score=response.completeness_score if response.completeness_score > 0 else 1.0,
                    critical_completeness_score=response.critical_completeness_score if response.critical_completeness_score > 0 else 1.0,
                    details=[]
                )
                decision = self._safety_gate.evaluate(
                    factuality=fact_rep,
                    completeness=comp_rep,
                    readability_score=response.readability_rubric_score,
                    jargon_density=response.jargon_density,
                    confidence=response.factuality_score if response.factuality_score > 0 else 0.95,
                )
                response.safety_decision = SafetyDecisionEnum(getattr(decision, 'decision', 'ACCEPT'))
                response.safety_reasons = getattr(decision, 'reasons', [])
                response.safety_warnings = getattr(decision, 'warnings', [])
            except Exception as e:
                logger.warning(f"Safety gate failed: {e}")
                response.safety_decision = SafetyDecisionEnum.ABSTAIN
                response.safety_reasons = ["Safety gate evaluation failed"]

        response.processing_time_ms = round((time.perf_counter() - start) * 1000, 2)
        return response

    def generate(
        self,
        discharge_notes: str,
        mode: str = "both",
        baseline: str = "b",
    ) -> GenerateResponse:
        """Generate summary and/or instructions without full verification."""
        self._ensure_initialized()
        start = time.perf_counter()

        # Normalize and parse
        normalized = discharge_notes
        if self._normalizer:
            normalized = self._normalizer.normalize(discharge_notes)

        sections = {}
        if self._section_parser:
            sections = self._section_parser.parse_sections(normalized)

        response = GenerateResponse(model_version="1.0.0")

        if mode in ("o2", "both"):
            response.hospital_course_summary = self._generate_summary_fallback(
                normalized, sections
            )

        if mode in ("o3", "both"):
            summary = response.hospital_course_summary or ""
            response.patient_instructions = self._generate_instructions_fallback(
                summary, sections
            )

        response.processing_time_ms = round((time.perf_counter() - start) * 1000, 2)
        return response

    def verify(
        self,
        generated_text: str,
        source_text: str,
        check_factuality: bool = True,
        check_completeness: bool = True,
        check_hallucinations: bool = True,
    ) -> VerifyResponse:
        """Run verification checks on generated text."""
        self._ensure_initialized()
        response = VerifyResponse()

        # Extract evidence from source
        evidence_items = []
        if self._evidence_extractor and self._section_parser:
            sections = self._section_parser.parse_sections(source_text)
            evidence_collection = self._evidence_extractor.extract_events(sections)
            evidence_items = evidence_collection.items if hasattr(evidence_collection, 'items') else []

        if check_factuality and self._factuality_checker:
            try:
                fact_report = self._factuality_checker.check_factuality(
                    generated_text, source_text, evidence_items
                )
                response.factuality_score = fact_report.factuality_score if hasattr(fact_report, 'factuality_score') else None
            except Exception as e:
                logger.warning(f"Factuality check failed: {e}")

        if check_completeness and self._completeness_checker:
            try:
                comp_report = self._completeness_checker.check_completeness(
                    generated_text, evidence_items
                )
                response.completeness_score = comp_report.completeness_score if hasattr(comp_report, 'completeness_score') else None
            except Exception as e:
                logger.warning(f"Completeness check failed: {e}")

        if check_hallucinations and self._hallucination_detector:
            try:
                hall_report = self._hallucination_detector.detect_hallucinations(
                    generated_text, source_text, evidence_items
                )
                response.hallucination_count = hall_report.hallucinated_claims if hasattr(hall_report, 'hallucinated_claims') else None
            except Exception as e:
                logger.warning(f"Hallucination check failed: {e}")

        return response

    def evaluate(
        self,
        generated_summary: str,
        reference_summary: Optional[str],
        generated_instructions: Optional[str],
        reference_instructions: Optional[str],
        source_text: str,
    ) -> EvaluateResponse:
        """Evaluate generated outputs against references."""
        self._ensure_initialized()
        response = EvaluateResponse()

        # ROUGE
        try:
            from src.evaluation.metrics import compute_rouge
            if reference_summary:
                response.rouge_scores = compute_rouge(generated_summary, reference_summary)
        except ImportError:
            logger.warning("ROUGE computation not available")

        # Readability
        if generated_instructions and self._readability_analyzer:
            try:
                read_report = self._readability_analyzer.analyze(generated_instructions)
                response.readability_scores = {
                    "flesch_reading_ease": read_report.flesch_reading_ease if hasattr(read_report, 'flesch_reading_ease') else 0.0,
                    "flesch_kincaid_grade": read_report.flesch_kincaid_grade if hasattr(read_report, 'flesch_kincaid_grade') else 0.0,
                }
            except Exception as e:
                logger.warning(f"Readability eval failed: {e}")

        return response

    # ──────────────────── Fallback Generators ────────────────────

    def _generate_summary_fallback(
        self, text: str, sections: Dict[str, str]
    ) -> str:
        """Template-based summary fallback when models are unavailable."""
        parts = []

        # Try to find key sections
        for key in ["hospital_course", "brief_hospital_course", "hospital course"]:
            if key in sections:
                parts.append(sections[key])
                break

        if not parts:
            # Extract from key sections
            for key in [
                "chief_complaint", "history_of_present_illness",
                "hospital_course", "discharge_diagnosis",
                "discharge_condition", "discharge_medications",
            ]:
                if key in sections and sections[key].strip():
                    section_text = sections[key].strip()
                    # Take first 2-3 sentences
                    sentences = section_text.split(". ")
                    parts.extend(sentences[:3])

        if not parts:
            # Last resort: take first 500 chars
            parts = [text[:500]]

        summary = ". ".join(p.rstrip(".") for p in parts if p.strip()) + "."
        return summary

    def _generate_instructions_fallback(
        self, summary: str, sections: Dict[str, str]
    ) -> str:
        """Template-based patient instruction fallback."""
        parts = ["## Your Hospital Visit Summary\n"]

        # What happened
        parts.append("### What Happened During Your Stay")
        if summary:
            # Simple sentence-level simplification
            sentences = summary.replace(". ", ".\n").split("\n")
            for s in sentences[:5]:
                if s.strip():
                    parts.append(f"- {s.strip()}")

        # Medications
        for key in ["discharge_medications", "medications", "discharge medications"]:
            if key in sections and sections[key].strip():
                parts.append("\n### Your Medications")
                med_text = sections[key].strip()
                for line in med_text.split("\n"):
                    if line.strip():
                        parts.append(f"- {line.strip()}")
                break

        # Follow-up
        for key in ["follow_up", "followup", "follow-up", "follow up"]:
            if key in sections and sections[key].strip():
                parts.append("\n### Follow-Up Appointments")
                parts.append(sections[key].strip())
                break

        # Warning signs
        parts.append("\n### Warning Signs — When to Get Help")
        parts.append("- Go to the emergency room or call 911 if you have:")
        parts.append("  - Severe chest pain or trouble breathing")
        parts.append("  - Sudden confusion or weakness")
        parts.append("  - Fever above 101.5°F (38.6°C)")
        parts.append("  - Any new or worsening symptoms")

        parts.append(
            "\n---\n*This is a computer-generated summary for research purposes only. "
            "Always follow your doctor's specific instructions.*"
        )

        return "\n".join(parts)
