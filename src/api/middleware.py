"""
HLTH-37 FastAPI Application — Middleware

Request ID injection, logging, error handling, and timing.
"""

from __future__ import annotations

import time
import uuid
import logging
from typing import Callable

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger(__name__)


class RequestIDMiddleware(BaseHTTPMiddleware):
    """Inject a unique request ID into every request/response."""

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        request_id = str(uuid.uuid4())
        request.state.request_id = request_id

        response = await call_next(request)
        response.headers["X-Request-ID"] = request_id
        return response


class TimingMiddleware(BaseHTTPMiddleware):
    """Record request processing time."""

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        start_time = time.perf_counter()

        response = await call_next(request)

        duration_ms = (time.perf_counter() - start_time) * 1000
        response.headers["X-Processing-Time-Ms"] = f"{duration_ms:.2f}"

        logger.info(
            "request_completed",
            extra={
                "path": request.url.path,
                "method": request.method,
                "status_code": response.status_code,
                "duration_ms": round(duration_ms, 2),
                "request_id": getattr(request.state, "request_id", "unknown"),
            },
        )
        return response


class SafeErrorMiddleware(BaseHTTPMiddleware):
    """Catch unhandled exceptions and return safe error responses.

    Never expose internal details or patient data in error messages.
    """

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        try:
            return await call_next(request)
        except Exception as exc:
            request_id = getattr(request.state, "request_id", str(uuid.uuid4()))
            logger.exception(
                "unhandled_error",
                extra={
                    "request_id": request_id,
                    "path": request.url.path,
                    "error_type": type(exc).__name__,
                },
            )
            from fastapi.responses import JSONResponse
            return JSONResponse(
                status_code=500,
                content={
                    "request_id": request_id,
                    "error": "Internal server error",
                    "detail": "An unexpected error occurred. Check server logs for details.",
                    "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                },
            )
