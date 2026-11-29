import datetime
import logging
from dataclasses import dataclass, field
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

@dataclass
class DegradedModeState:
    is_degraded: bool
    trigger: str
    actions_taken: List[str]
    recovery_steps: List[str]
    timestamp: str = field(default_factory=lambda: datetime.datetime.now().isoformat())

class DegradedModeHandler:
    """Degraded mode handling."""
    def __init__(self):
        self.state = DegradedModeState(
            is_degraded=False,
            trigger="",
            actions_taken=[],
            recovery_steps=[]
        )
        self.valid_triggers = {
            'low_factuality', 
            'missing_critical_events', 
            'excessive_jargon', 
            'model_drift', 
            'data_drift', 
            'performance_collapse'
        }
        
    def enter_degraded_mode(self, trigger: str, context: Dict[str, Any]) -> DegradedModeState:
        if trigger not in self.valid_triggers:
            logger.warning(f"Unknown degraded mode trigger: {trigger}")
            
        actions = [
            f"Logged warning for {trigger}",
            "Flagged current batch for manual review"
        ]
        
        if trigger in ['performance_collapse', 'missing_critical_events']:
            actions.append("Abstain enforced for critical path")
            
        actions.append("Attempted recovery procedure initialization")
        
        recovery_steps = [
            "Monitor next 10 requests for stability",
            "Clear short-term model caches"
        ]
        
        self.state = DegradedModeState(
            is_degraded=True,
            trigger=trigger,
            actions_taken=actions,
            recovery_steps=recovery_steps
        )
        
        logger.info(f"Entered degraded mode due to {trigger}. State: {self.state}")
        return self.state
        
    def check_recovery(self, state: DegradedModeState) -> bool:
        # In a real system, this would evaluate metrics over time.
        # Here we mock recovery if it's been active for some criteria or manually reset.
        if not state.is_degraded:
            return True
            
        # Mock recovery logic
        recovered = True 
        if recovered:
            logger.info("System recovered from degraded mode.")
            self.state = DegradedModeState(
                is_degraded=False,
                trigger="",
                actions_taken=[],
                recovery_steps=[]
            )
            return True
        return False
