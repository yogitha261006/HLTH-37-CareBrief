"""
HLTH-37 FastAPI Application — Route Handlers

Implements all API endpoints for the discharge summary system.
"""

from __future__ import annotations

import time
import logging
from typing import Optional

from fastapi import APIRouter, HTTPException, Request

from src.api.schemas import (
    AnalyzeRequest,
    AnalyzeResponse,
    GenerateRequest,
    GenerateResponse,
    VerifyRequest,
    VerifyResponse,
    EvaluateRequest,
    EvaluateResponse,
    HealthResponse,
    VersionResponse,
    ErrorResponse,
    EvidenceItemResponse,
    ClaimVerificationResponse,
    ClaimStatus,
    SafetyDecisionEnum,
)

logger = logging.getLogger(__name__)

router = APIRouter()

# ─── Lazy pipeline initialization ───
_pipeline = None


def _get_pipeline():
    """Lazy-load the integrated pipeline to avoid import-time model loading."""
    global _pipeline
    if _pipeline is None:
        from src.api._pipeline_adapter import PipelineAdapter
        _pipeline = PipelineAdapter()
    return _pipeline


# ──────────────────────────── Health & Version ────────────────────────────


@router.get("/health", response_model=HealthResponse, tags=["System"])
async def health_check():
    """Health check endpoint."""
    import os
    start_time = getattr(health_check, "_start_time", None)
    if start_time is None:
        health_check._start_time = time.time()
        start_time = health_check._start_time

    return HealthResponse(
        status="healthy",
        version="1.0.0",
        models_loaded=_pipeline is not None,
        data_mode=os.getenv("DATASET_MODE", "fixture"),
        uptime_seconds=round(time.time() - start_time, 1),
    )


@router.get("/version", response_model=VersionResponse, tags=["System"])
async def get_version():
    """Return system version and configuration info."""
    import os
    return VersionResponse(
        project="HLTH-37",
        version="1.0.0",
        api_version="v1",
        models={
            "generative": os.getenv("GENERATIVE_MODEL", "sshleifer/distilbart-cnn-12-6"),
            "entailment": os.getenv("ENTAILMENT_MODEL", "cross-encoder/nli-deberta-v3-small"),
            "embedding": os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2"),
        },
        config_version="1.0.0",
        dataset_mode=os.getenv("DATASET_MODE", "fixture"),
        disclaimer="Research prototype — not for clinical decision-making.",
    )


# ──────────────────────────── Core Endpoints ────────────────────────────


@router.post("/analyze", response_model=AnalyzeResponse, tags=["Analysis"])
async def analyze_record(request: AnalyzeRequest, req: Request):
    """Run the complete end-to-end analysis pipeline.

    Steps: validate → preprocess → extract evidence → O2 summary → verify →
    O3 instructions → readability → safety gate → final result.
    """
    start = time.perf_counter()
    request_id = getattr(req.state, "request_id", "unknown")
    logger.info("analyze_start", extra={"request_id": request_id})

    try:
        pipeline = _get_pipeline()
        result = pipeline.analyze(
            discharge_notes=request.discharge_notes,
            hadm_id=request.hadm_id,
            config_overrides=request.config_overrides,
        )
        result.request_id = request_id
        result.processing_time_ms = round((time.perf_counter() - start) * 1000, 2)
        return result

    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        logger.exception("analyze_error", extra={"request_id": request_id})
        raise HTTPException(status_code=500, detail="Analysis pipeline error")


@router.post("/generate", response_model=GenerateResponse, tags=["Generation"])
async def generate_output(request: GenerateRequest, req: Request):
    """Generate hospital course summary and/or patient instructions."""
    start = time.perf_counter()
    request_id = getattr(req.state, "request_id", "unknown")

    try:
        pipeline = _get_pipeline()
        result = pipeline.generate(
            discharge_notes=request.discharge_notes,
            mode=request.mode,
            baseline=request.baseline,
        )
        result.request_id = request_id
        result.processing_time_ms = round((time.perf_counter() - start) * 1000, 2)
        return result

    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        logger.exception("generate_error", extra={"request_id": request_id})
        raise HTTPException(status_code=500, detail="Generation error")


@router.post("/verify", response_model=VerifyResponse, tags=["Verification"])
async def verify_output(request: VerifyRequest, req: Request):
    """Verify generated text against source for factuality and completeness."""
    start = time.perf_counter()
    request_id = getattr(req.state, "request_id", "unknown")

    try:
        pipeline = _get_pipeline()
        result = pipeline.verify(
            generated_text=request.generated_text,
            source_text=request.source_text,
            check_factuality=request.check_factuality,
            check_completeness=request.check_completeness,
            check_hallucinations=request.check_hallucinations,
        )
        result.request_id = request_id
        result.processing_time_ms = round((time.perf_counter() - start) * 1000, 2)
        return result

    except Exception as e:
        logger.exception("verify_error", extra={"request_id": request_id})
        raise HTTPException(status_code=500, detail="Verification error")


@router.post("/evaluate", response_model=EvaluateResponse, tags=["Evaluation"])
async def evaluate_output(request: EvaluateRequest, req: Request):
    """Evaluate generated outputs against reference standards."""
    start = time.perf_counter()
    request_id = getattr(req.state, "request_id", "unknown")

    try:
        pipeline = _get_pipeline()
        result = pipeline.evaluate(
            generated_summary=request.generated_summary,
            reference_summary=request.reference_summary,
            generated_instructions=request.generated_instructions,
            reference_instructions=request.reference_instructions,
            source_text=request.source_text,
        )
        result.request_id = request_id
        result.processing_time_ms = round((time.perf_counter() - start) * 1000, 2)
        return result

    except Exception as e:
        logger.exception("evaluate_error", extra={"request_id": request_id})
        raise HTTPException(status_code=500, detail="Evaluation error")


# ──────────────────────────── Patient Data Endpoints ────────────────────────────


@router.get("/patients", tags=["Patient Records"])
async def list_patients():
    """List available fixture patient records for research demonstration."""
    import json
    from pathlib import Path

    fixture_path = Path("data/fixtures/fixture_records.json")
    if not fixture_path.exists():
        fixture_path = Path(__file__).resolve().parents[2] / "data" / "fixtures" / "fixture_records.json"

    if fixture_path.exists():
        with open(fixture_path, "r", encoding="utf-8") as f:
            records = json.load(f)
            return [
                {
                    "hadm_id": r["hadm_id"],
                    "subject_id": r["subject_id"],
                    "chief_complaint": r.get("discharge_notes", "").split("\n")[0].replace("CHIEF COMPLAINT:", "").strip(),
                    "brief_hospital_course": r.get("brief_hospital_course", ""),
                    "discharge_instructions": r.get("discharge_instructions", ""),
                    "discharge_notes": r.get("discharge_notes", ""),
                }
                for r in records
            ]
    return []


@router.get("/patients/{hadm_id}", tags=["Patient Records"])
async def get_patient_detail(hadm_id: int):
    """Get full record details for a specific patient HADM ID."""
    import json
    from pathlib import Path

    fixture_path = Path("data/fixtures/fixture_records.json")
    if not fixture_path.exists():
        fixture_path = Path(__file__).resolve().parents[2] / "data" / "fixtures" / "fixture_records.json"

    if fixture_path.exists():
        with open(fixture_path, "r", encoding="utf-8") as f:
            records = json.load(f)
            for r in records:
                if r["hadm_id"] == hadm_id:
                    return r
    raise HTTPException(status_code=404, detail=f"Patient HADM ID {hadm_id} not found")

