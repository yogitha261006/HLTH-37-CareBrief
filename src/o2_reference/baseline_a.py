import time
from datetime import datetime
from typing import Any, Dict

from src.models.extractive import ExtractiveModel
from .config import O2Config
from .schema import O2Result

class ExtractivePipeline:
    """
    Extractive Baseline (A).
    Pipeline: parse sections -> extract evidence -> score relevance -> select sentences -> format summary
    """
    def __init__(self, config: O2Config):
        self.config = config
        
        # Configure model based on O2Config
        model_config = {
            'max_sentences': self.config.extractive_max_sentences,
            'min_sentences': self.config.extractive_min_sentences,
            'relevance_threshold': self.config.extractive_relevance_threshold
        }
        self.model = ExtractiveModel(config=model_config)

    def run(self, record: Dict[str, Any]) -> O2Result:
        """
        Run the extractive pipeline on a single record.
        """
        start_time = time.time()
        
        # 1. Parse sections (Simulated for this implementation, normally use src.preprocessing)
        text = record.get("text", "")
        record_id = record.get("id", record.get("record_id", "unknown"))
        reference_summary = record.get("summary", "")
        
        # 2. Extract evidence (Simulated)
        evidence_data = {"dummy_evidence": "Extracted evidence"}
        
        # 3 & 4. Score relevance and select sentences (done in the model)
        gen_result = self.model.generate(text, evidence=evidence_data)
        
        # 5. Format summary
        summary = gen_result.text
        
        latency = (time.time() - start_time) * 1000 + gen_result.latency_ms
        
        return O2Result(
            record_id=record_id,
            summary=summary,
            reference_summary=reference_summary,
            evidence_ids=gen_result.evidence_ids,
            evidence_texts=evidence_data,
            model_name=gen_result.metadata.get("name", "ExtractiveModel"),
            model_version=gen_result.metadata.get("version", "1.0"),
            baseline="a",
            config=self.config.dict(),
            latency_ms=latency,
            timestamp=datetime.utcnow().isoformat(),
            seed=self.config.seed
        )
