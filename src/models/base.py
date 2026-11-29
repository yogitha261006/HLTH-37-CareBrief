import os
import time
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

@dataclass
class GenerationResult:
    """
    Result of a model generation or extraction process.
    """
    text: str
    metadata: Dict[str, Any] = field(default_factory=dict)
    evidence_ids: List[str] = field(default_factory=list)
    confidence: float = 1.0
    latency_ms: float = 0.0

class BaseModel(ABC):
    """
    Abstract base class for all summary generation models (extractive or generative).
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        Initialize the model with an optional configuration.
        """
        self.config = config or {}
        self.is_mock = os.environ.get("USE_MOCK_MODELS", "false").lower() in ("true", "1", "yes")

    @abstractmethod
    def generate(self, input_text: str, evidence: Any = None, **kwargs) -> GenerationResult:
        """
        Generate a summary from the given text and evidence.
        
        Args:
            input_text: The input text to summarize.
            evidence: Optional evidence data to constrain or guide generation.
            **kwargs: Additional model-specific parameters.
            
        Returns:
            A GenerationResult containing the summary text and metadata.
        """
        pass

    @abstractmethod
    def get_model_info(self) -> Dict[str, str]:
        """
        Get metadata about the model (name, version, type).
        """
        pass
