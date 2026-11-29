import time
from datetime import datetime
from typing import Any, Dict

from src.models.generative import GenerativeModel
from src.models.prompts import load_prompt, format_prompt
from .config import O2Config
from .schema import O2Result

class GenerativePipeline:
    """
    Generative Baseline (B).
    Pipeline: parse sections -> extract evidence -> format prompt -> generate -> post-process
    """
    def __init__(self, config: O2Config):
        self.config = config
        
        # Configure model based on O2Config
        model_config = {
            'model_name': self.config.generative_model_name,
            'max_input_length': self.config.generative_max_input_length,
            'max_output_length': self.config.generative_max_output_length,
            'num_beams': self.config.generative_num_beams,
            'temperature': self.config.generative_temperature
        }
        self.model = GenerativeModel(config=model_config)
        self.prompt_template = load_prompt(self.config.prompt_name)

    def run(self, record: Dict[str, Any]) -> O2Result:
        """
        Run the generative pipeline on a single record.
        """
        start_time = time.time()
        
        # 1. Parse sections (Simulated)
        text = record.get("text", "")
        record_id = record.get("id", record.get("record_id", "unknown"))
        reference_summary = record.get("summary", "")
        
        # 2. Extract evidence (Simulated)
        evidence_data = {"dummy_evidence": "Extracted evidence"}
        
        # 3. Format prompt
        # Convert evidence dict to string representation for the prompt
        evidence_str = "\n".join([f"- {k}: {v}" for k, v in evidence_data.items()])
        formatted_prompt = format_prompt(self.prompt_template, text=text, evidence=evidence_str)
        
        # 4. Generate
        gen_result = self.model.generate(
            formatted_prompt, 
            evidence=evidence_data,
            # Pass any runtime overrides if needed
        )
        
        # 5. Post-process
        summary = gen_result.text.strip()
        
        latency = (time.time() - start_time) * 1000 + gen_result.latency_ms
        
        return O2Result(
            record_id=record_id,
            summary=summary,
            reference_summary=reference_summary,
            evidence_ids=gen_result.evidence_ids,
            evidence_texts=evidence_data,
            model_name=gen_result.metadata.get("name", self.config.generative_model_name),
            model_version=gen_result.metadata.get("version", "latest"),
            baseline="b",
            config=self.config.dict(),
            latency_ms=latency,
            timestamp=datetime.utcnow().isoformat(),
            seed=self.config.seed
        )
