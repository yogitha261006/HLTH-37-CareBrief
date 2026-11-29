"""
HLTH-37 FastAPI Application — Request/Response Schemas

Pydantic v2 models for API validation.
"""

from __future__ import annotations

import uuid
from datetime import datetime
from enum import Enum
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class SafetyDecisionEnum(str, Enum):
    """Safety gate decision states."""
    ACCEPT = "ACCEPT"
    REVIEW = "REVIEW"
    ABSTAIN = "ABSTAIN"


class ClaimStatus(str, Enum):
    """Claim verification status."""
    SUPPORTED = "SUPPORTED"
    UNSUPPORTED = "UNSUPPORTED"
    UNCERTAIN = "UNCERTAIN"


# ──────────────────────────── Request Models ────────────────────────────


class AnalyzeRequest(BaseModel):
    """Request to analyze a discharge record end-to-end."""
    discharge_notes: str = Field(
        ..., min_length=50, description="Full discharge notes text"
    )
    hadm_id: Optional[str] = Field(None, description="Hospital admission ID")
    subject_id: Optional[str] = Field(None, description="Patient subject ID")
    config_overrides: Optional[Dict[str, Any]] = Field(
        None, description="Optional configuration overrides"
    )


class GenerateRequest(BaseModel):
    """Request to generate summary or instructions only."""
    discharge_notes: str = Field(..., min_length=50)
    mode: str = Field(
        "both", pattern="^(o2|o3|both)$",
        description="Generation mode: 'o2' for summary, 'o3' for instructions, 'both'"
    )
    baseline: str = Field(
        "b", pattern="^(a|b|both)$",
        description="O2 baseline to use: 'a' (extractive), 'b' (generative), 'both'"
    )


class VerifyRequest(BaseModel):
    """Request to verify a generated summary against source."""
    generated_text: str = Field(..., min_length=10)
    source_text: str = Field(..., min_length=50)
    check_factuality: bool = Field(True)
    check_completeness: bool = Field(True)
    check_hallucinations: bool = Field(True)


class EvaluateRequest(BaseModel):
    """Request to evaluate generated outputs against references."""
    generated_summary: str = Field(..., min_length=10)
    reference_summary: Optional[str] = Field(None)
    generated_instructions: Optional[str] = Field(None)
    reference_instructions: Optional[str] = Field(None)
    source_text: str = Field(..., min_length=50)


# ──────────────────────────── Evidence Models ────────────────────────────


class EvidenceItemResponse(BaseModel):
    """A single evidence item."""
    evidence_id: str
    category: str
    text: str
    source_section: str
    confidence: float


class ClaimVerificationResponse(BaseModel):
    """Verification result for a single claim."""
    claim: str
    status: ClaimStatus
    confidence: float
    evidence_ids: List[str]
    explanation: str


# ──────────────────────────── Response Models ────────────────────────────


class AnalyzeResponse(BaseModel):
    """Full analysis response."""
    request_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: str = Field(default_factory=lambda: datetime.utcnow().isoformat())
    hadm_id: Optional[str] = None

    # Source evidence
    evidence: List[EvidenceItemResponse] = []
    evidence_count: int = 0

    # O2 Summary
    hospital_course_summary: str = ""
    summary_baseline: str = ""
    summary_model: str = ""

    # O2 Verification
    factuality_score: float = 0.0
    completeness_score: float = 0.0
    critical_completeness_score: float = 0.0
    claim_verifications: List[ClaimVerificationResponse] = []
    hallucination_count: int = 0

    # O3 Instructions
    patient_instructions: str = ""

    # Readability
    readability_flesch_ease: float = 0.0
    readability_grade_level: float = 0.0
    readability_rubric_score: float = 0.0
    jargon_density: float = 0.0
    jargon_terms_found: List[str] = []

    # Safety
    safety_decision: SafetyDecisionEnum = SafetyDecisionEnum.ABSTAIN
    safety_reasons: List[str] = []
    safety_warnings: List[str] = []

    # Metadata
    processing_time_ms: float = 0.0
    model_version: str = ""
    config_version: str = ""
    data_mode: str = "fixture"
    is_demo: bool = True


class GenerateResponse(BaseModel):
    """Generation-only response."""
    request_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: str = Field(default_factory=lambda: datetime.utcnow().isoformat())
    hospital_course_summary: Optional[str] = None
    patient_instructions: Optional[str] = None
    evidence: List[EvidenceItemResponse] = []
    processing_time_ms: float = 0.0
    model_version: str = ""


class VerifyResponse(BaseModel):
    """Verification response."""
    request_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: str = Field(default_factory=lambda: datetime.utcnow().isoformat())
    factuality_score: Optional[float] = None
    completeness_score: Optional[float] = None
    hallucination_count: Optional[int] = None
    claim_verifications: List[ClaimVerificationResponse] = []
    missing_events: List[str] = []
    processing_time_ms: float = 0.0


class EvaluateResponse(BaseModel):
    """Evaluation metrics response."""
    request_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: str = Field(default_factory=lambda: datetime.utcnow().isoformat())
    rouge_scores: Optional[Dict[str, Dict[str, float]]] = None
    factuality_score: Optional[float] = None
    completeness_score: Optional[float] = None
    readability_scores: Optional[Dict[str, float]] = None
    rubric_score: Optional[float] = None
    processing_time_ms: float = 0.0


class HealthResponse(BaseModel):
    """Health check response."""
    status: str = "healthy"
    version: str = "1.0.0"
    timestamp: str = Field(default_factory=lambda: datetime.utcnow().isoformat())
    models_loaded: bool = False
    data_mode: str = "fixture"
    uptime_seconds: float = 0.0


class VersionResponse(BaseModel):
    """Version information response."""
    project: str = "HLTH-37"
    version: str = "1.0.0"
    api_version: str = "v1"
    models: Dict[str, str] = {}
    config_version: str = ""
    dataset_mode: str = "fixture"
    disclaimer: str = "Research prototype — not for clinical decision-making."


class ErrorResponse(BaseModel):
    """Error response."""
    request_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    error: str
    detail: Optional[str] = None
    timestamp: str = Field(default_factory=lambda: datetime.utcnow().isoformat())
