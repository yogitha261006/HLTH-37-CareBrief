"""
HLTH-37 FastAPI Application — Main Entry Point

Configures and starts the FastAPI application with middleware, CORS, and routes.

Usage:
    uvicorn src.api.main:app --host 0.0.0.0 --port 8000 --reload
"""

from __future__ import annotations

import os
import logging

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from src.api.routes import router
from src.api.middleware import RequestIDMiddleware, TimingMiddleware, SafeErrorMiddleware

# Load environment
load_dotenv()

# Configure logging
log_level = os.getenv("LOG_LEVEL", "INFO").upper()
logging.basicConfig(
    level=getattr(logging, log_level, logging.INFO),
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


# ──────────────────────────── Lifespan ────────────────────────────

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan: startup and shutdown."""
    logger.info(
        "HLTH-37 API starting",
        extra={
            "version": "1.0.0",
            "dataset_mode": os.getenv("DATASET_MODE", "fixture"),
            "log_level": log_level,
        },
    )
    yield
    logger.info("HLTH-37 API shutting down")


# ──────────────────────────── App Setup ────────────────────────────

app = FastAPI(
    title="HLTH-37: Hospital-Course Summaries & Patient-Facing Discharge Instructions",
    description=(
        "Research prototype for generating factually faithful hospital-course summaries "
        "and controlled-reading-level patient-facing discharge instructions.\n\n"
        "⚠️ **DISCLAIMER**: This is a research prototype — not for clinical decision-making."
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan,
)

# ──────────────────────────── Middleware ────────────────────────────

# Order matters: outermost middleware runs first
app.add_middleware(SafeErrorMiddleware)
app.add_middleware(TimingMiddleware)
app.add_middleware(RequestIDMiddleware)

# CORS
cors_origins = os.getenv("CORS_ORIGINS", "http://localhost:5173,http://localhost:3000")
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins.split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["X-Request-ID", "X-Processing-Time-Ms"],
)

# ──────────────────────────── Routes ────────────────────────────

api_prefix = os.getenv("API_PREFIX", "/api/v1")
app.include_router(router, prefix=api_prefix)


# ──────────────────────────── Root ────────────────────────────

@app.get("/", tags=["Root"])
async def root():
    """Root endpoint with project info and disclaimer."""
    return {
        "project": "HLTH-37",
        "title": "Hospital-Course Summaries & Patient-Facing Discharge Instructions",
        "version": "1.0.0",
        "docs": "/docs",
        "api": f"{api_prefix}/health",
        "disclaimer": "Research prototype — not for clinical decision-making.",
    }
