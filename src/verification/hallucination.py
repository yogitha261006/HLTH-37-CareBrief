from dataclasses import dataclass
from typing import List, Dict, Any
from src.verification.claim_extractor import Claim
from src.verification.factuality import FactualityChecker, FactualityReport
from src.evidence.schema import EvidenceCollection

@dataclass
class HallucinationReport:
    total_claims: int
    hallucinated_claims: int
    hallucination_rate: float
    details: List[Dict[str, Any]]

class HallucinationDetector:
    """Hallucination detection."""
    def __init__(self, confidence_threshold: float = 0.4):
        self.confidence_threshold = confidence_threshold
        self.factuality_checker = FactualityChecker(
            supported_threshold=0.75,
            unsupported_threshold=self.confidence_threshold
        )
        
    def detect_hallucinations(self, generated_text: str, source_text: str, evidence: EvidenceCollection) -> HallucinationReport:
        # Cross-reference with factuality checker
        factuality_report = self.factuality_checker.check_factuality(generated_text, source_text, evidence)
        
        total_claims = len(factuality_report.claims)
        hallucinated = 0
        details = []
        
        source_lower = source_text.lower()
        
        for result in factuality_report.details:
            is_hallucinated = False
            
            # A hallucination = claim in generated text with NO supporting evidence AND NOT in source text
            if result.status == "UNSUPPORTED" or result.confidence < self.confidence_threshold:
                # Check if it's in the source text directly
                claim_words = set(result.claim.text.lower().split())
                source_words = set(source_lower.split())
                overlap = len(claim_words.intersection(source_words))
                overlap_ratio = overlap / len(claim_words) if claim_words else 0
                
                if overlap_ratio < 0.5: # Not well-represented in source
                    is_hallucinated = True
                    
            if is_hallucinated:
                hallucinated += 1
                details.append({
                    "claim": result.claim.text,
                    "confidence": result.confidence,
                    "reason": "Unsupported by evidence and missing from source text."
                })
                
        rate = hallucinated / total_claims if total_claims > 0 else 0.0
        
        return HallucinationReport(
            total_claims=total_claims,
            hallucinated_claims=hallucinated,
            hallucination_rate=rate,
            details=details
        )
