import logging
import re
import structlog
from typing import Any, Dict, MutableMapping

# Simple regex for mimicking PHI redaction (e.g. [**...**])
PHI_PATTERN = re.compile(r"\[\*\*.*?\*\*\]")

def redact_phi_processor(logger: logging.Logger, log_method: str, event_dict: MutableMapping[str, Any]) -> MutableMapping[str, Any]:
    """Redact PHI from log messages if present."""
    for key, value in event_dict.items():
        if isinstance(value, str):
            event_dict[key] = PHI_PATTERN.sub("[REDACTED]", value)
    return event_dict

def setup_logging(level: str = "INFO", redact_phi: bool = True) -> None:
    """Configure structured logging."""
    processors = [
        structlog.stdlib.add_log_level,
        structlog.stdlib.add_logger_name,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        structlog.processors.UnicodeDecoder(),
    ]
    
    if redact_phi:
        processors.append(redact_phi_processor)
        
    processors.append(structlog.processors.JSONRenderer())
    
    structlog.configure(
        processors=processors,
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )
    
    logging.basicConfig(
        format="%(message)s",
        level=getattr(logging, level.upper(), logging.INFO),
    )

def get_logger(name: str) -> structlog.BoundLogger:
    return structlog.get_logger(name)
