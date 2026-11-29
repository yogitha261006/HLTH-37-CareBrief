import os
import time
from typing import Any, Dict, List, Optional

from .base import BaseModel, GenerationResult

class GenerativeModel(BaseModel):
    """
    Generative summarization model using HuggingFace Transformers.
    """
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        super().__init__(config)
        self.model_name = self.config.get('model_name', 'sshleifer/distilbart-cnn-12-6')
        self.max_input_length = self.config.get('max_input_length', 1024)
        self.max_output_length = self.config.get('max_output_length', 150)
        self.num_beams = self.config.get('num_beams', 4)
        self.temperature = self.config.get('temperature', 1.0)
        
        self.tokenizer = None
        self.model = None
        self._loaded = False
        self.device = "cpu"

    def _load_model(self):
        if self._loaded or self.is_mock:
            return
            
        try:
            import torch
            from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
            
            self.device = "cuda" if torch.cuda.is_available() else "cpu"
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self.model = AutoModelForSeq2SeqLM.from_pretrained(self.model_name).to(self.device)
            self._loaded = True
        except ImportError:
            print("Warning: transformers or torch not installed. Falling back to mock mode.")
            self.is_mock = True
        except Exception as e:
            print(f"Error loading model {self.model_name}: {e}. Falling back to mock mode.")
            self.is_mock = True

    def generate(self, input_text: str, evidence: Any = None, **kwargs) -> GenerationResult:
        start_time = time.time()
        
        if not self._loaded and not self.is_mock:
            self._load_model()
            
        if self.is_mock:
            time.sleep(0.1) # Simulate some work
            return GenerationResult(
                text=f"Mock generative summary for: {input_text[:50]}...",
                metadata=self.get_model_info(),
                evidence_ids=["mock_evidence_gen"],
                confidence=0.85,
                latency_ms=(time.time() - start_time) * 1000
            )
            
        # Actual generation
        inputs = self.tokenizer(
            input_text, 
            max_length=self.max_input_length, 
            truncation=True, 
            return_tensors="pt"
        ).to(self.device)
        
        summary_ids = self.model.generate(
            inputs["input_ids"], 
            num_beams=kwargs.get('num_beams', self.num_beams), 
            max_length=kwargs.get('max_output_length', self.max_output_length),
            temperature=kwargs.get('temperature', self.temperature),
            early_stopping=True
        )
        
        summary = self.tokenizer.decode(summary_ids[0], skip_special_tokens=True)
        latency = (time.time() - start_time) * 1000
        
        return GenerationResult(
            text=summary,
            metadata=self.get_model_info(),
            evidence_ids=["gen_evidence"],
            confidence=0.9,
            latency_ms=latency
        )

    def get_model_info(self) -> Dict[str, str]:
        return {
            "name": self.model_name,
            "version": "transformers-latest",
            "type": "generative",
            "is_mock": str(self.is_mock),
            "device": self.device
        }
