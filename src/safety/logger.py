import os
import json
import threading
from typing import Dict, Any
from src.safety.gate import SafetyDecision

class SafetyLogger:
    """Safety decision logging."""
    def __init__(self, log_dir: str = "artifacts/logs/safety/"):
        self.log_dir = log_dir
        self.lock = threading.Lock()
        
        if not os.path.exists(self.log_dir):
            os.makedirs(self.log_dir, exist_ok=True)
            
    def log_decision(self, decision: SafetyDecision, record_id: str, context: Dict[str, Any]) -> None:
        log_entry = {
            "timestamp": decision.timestamp,
            "record_id": record_id,
            "decision": decision.decision,
            "reasons": decision.reasons,
            "warnings": decision.warnings,
            "scores": decision.scores,
            "model_version": context.get("model_version", "unknown"),
            "config_version": context.get("config_version", "unknown")
        }
        
        # Group by day for rotation
        date_str = decision.timestamp[:10]
        log_file = os.path.join(self.log_dir, f"safety_decisions_{date_str}.jsonl")
        
        with self.lock:
            with open(log_file, 'a') as f:
                f.write(json.dumps(log_entry) + "\n")
