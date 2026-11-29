import os
import json
from typing import Any, Dict, List, Optional
from datetime import datetime

from .config import O2Config
from .generator import O2Generator
from .schema import O2Result

class O2Pipeline:
    """
    End-to-end O2 pipeline.
    Steps: load config -> validate record -> preprocess -> extract evidence -> generate summary -> return result
    """
    def __init__(self, config_path: Optional[str] = None):
        if config_path and os.path.exists(config_path):
            self.config = O2Config.load_from_yaml(config_path)
        else:
            self.config = O2Config()
            
        self.generator = O2Generator(self.config)
        
        # In a real scenario, these would be proper imports from src.preprocessing
        # self.normalizer = Normalizer()
        # self.section_parser = SectionParser()
        # self.evidence_extractor = EvidenceExtractor()

    def validate_record(self, record: Dict[str, Any]) -> bool:
        """Validate input record structure."""
        if not isinstance(record, dict):
            return False
        if "text" not in record or not record["text"].strip():
            return False
        return True

    def preprocess(self, record: Dict[str, Any]) -> Dict[str, Any]:
        """Preprocess the record."""
        # Simulated preprocessing
        processed = dict(record)
        if "id" not in processed:
            processed["id"] = f"rec_{datetime.now().timestamp()}"
        return processed

    def process_record(self, record: Dict[str, Any], baseline: str = "b") -> Any:
        """
        Process a single record end-to-end.
        """
        if not self.validate_record(record):
            raise ValueError(f"Invalid record format: {record.get('id', 'unknown')}")
            
        processed_record = self.preprocess(record)
        
        # Generate summary
        result = self.generator.generate(processed_record, baseline=baseline)
        return result

    def process_batch(self, records: List[Dict[str, Any]], baseline: str = "b") -> List[Any]:
        """
        Process a batch of records.
        """
        results = []
        for record in records:
            try:
                res = self.process_record(record, baseline=baseline)
                results.append(res)
            except Exception as e:
                print(f"Error processing record {record.get('id', 'unknown')}: {e}")
                # Depending on requirements, we might want to append an error result or skip
        return results
