import datetime
from dataclasses import dataclass, field
from typing import List, Dict, Any
from src.verification.factuality import FactualityReport
from src.verification.completeness import CompletenessReport

@dataclass
class SafetyDecision:
    decision: str  # ACCEPT, REVIEW, ABSTAIN
    reasons: List[str]
    warnings: List[str]
    scores: Dict[str, float]
    timestamp: str = field(default_factory=lambda: datetime.datetime.now().isoformat())

class SafetyGate:
    """Safety gate implementing ACCEPT/REVIEW/ABSTAIN."""
    def __init__(self, configs: Dict[str, Any] = None):
        self.configs = configs or {}
        # Defaults
        self.abstain_factuality = self.configs.get('abstain_factuality', 0.65)
        self.abstain_critical_completeness = self.configs.get('abstain_critical_completeness', 1.0)
        self.abstain_confidence = self.configs.get('abstain_confidence', 0.6)
        
        self.review_factuality = self.configs.get('review_factuality', 0.85)
        self.review_completeness = self.configs.get('review_completeness', 0.95)
        self.review_readability = self.configs.get('review_readability', 60.0)
        self.review_jargon = self.configs.get('review_jargon', 0.10)
        
    def evaluate(
        self, 
        factuality: FactualityReport, 
        completeness: CompletenessReport, 
        readability_score: float, 
        jargon_density: float, 
        confidence: float
    ) -> SafetyDecision:
        
        scores = {
            "factuality": factuality.factuality_score,
            "completeness": completeness.completeness_score,
            "critical_completeness": completeness.critical_completeness_score,
            "readability": readability_score,
            "jargon_density": jargon_density,
            "confidence": confidence
        }
        
        reasons = []
        warnings = []
        
        # ABSTAIN checks
        is_abstain = False
        if factuality.factuality_score < self.abstain_factuality:
            is_abstain = True
            reasons.append(f"Factuality ({factuality.factuality_score:.2f}) below abstain threshold ({self.abstain_factuality}).")
        if completeness.critical_completeness_score < self.abstain_critical_completeness:
            is_abstain = True
            reasons.append(f"Critical completeness ({completeness.critical_completeness_score:.2f}) below abstain threshold ({self.abstain_critical_completeness}).")
        if confidence < self.abstain_confidence:
            is_abstain = True
            reasons.append(f"Confidence ({confidence:.2f}) below abstain threshold ({self.abstain_confidence}).")
            
        if is_abstain:
            return SafetyDecision(decision="ABSTAIN", reasons=reasons, warnings=warnings, scores=scores)
            
        # REVIEW checks
        is_review = False
        if factuality.factuality_score < self.review_factuality:
            is_review = True
            warnings.append(f"Factuality ({factuality.factuality_score:.2f}) below review threshold ({self.review_factuality}).")
        if completeness.completeness_score < self.review_completeness:
            is_review = True
            warnings.append(f"Completeness ({completeness.completeness_score:.2f}) below review threshold ({self.review_completeness}).")
        if readability_score < self.review_readability:
            is_review = True
            warnings.append(f"Readability ({readability_score:.2f}) below review threshold ({self.review_readability}).")
        if jargon_density > self.review_jargon:
            is_review = True
            warnings.append(f"Jargon density ({jargon_density:.2f}) above review threshold ({self.review_jargon}).")
            
        if is_review:
            return SafetyDecision(decision="REVIEW", reasons=warnings, warnings=warnings, scores=scores)
            
        # ACCEPT
        reasons.append("All safety thresholds met.")
        return SafetyDecision(decision="ACCEPT", reasons=reasons, warnings=warnings, scores=scores)
