from dataclasses import dataclass
from typing import List, Dict, Any
from src.verification.claim_extractor import ClaimExtractor, Claim
from src.verification.evidence_checker import EvidenceChecker, ClaimVerificationResult
from src.evidence.schema import EvidenceCollection

@dataclass
class FactualityReport:
    claims: List[Claim]
    supported_count: int
    unsupported_count: int
    uncertain_count: int
    factuality_score: float
    details: List[ClaimVerificationResult]

class FactualityChecker:
    """Claim-level factuality assessment."""
    def __init__(self, supported_threshold: float = 0.75, unsupported_threshold: float = 0.4):
        self.extractor = ClaimExtractor()
        self.checker = EvidenceChecker(
            supported_threshold=supported_threshold,
            unsupported_threshold=unsupported_threshold
        )
        
    def check_factuality(self, generated_text: str, source_text: str, evidence: EvidenceCollection) -> FactualityReport:
        claims = self.extractor.extract_claims(generated_text)
        
        if not claims:
            return FactualityReport(
                claims=[],
                supported_count=0,
                unsupported_count=0,
                uncertain_count=0,
                factuality_score=1.0,
                details=[]
            )
            
        details = []
        supported_count = 0
        unsupported_count = 0
        uncertain_count = 0
        
        evidence_items = evidence.items if evidence and hasattr(evidence, 'items') else []
        
        for claim in claims:
            result = self.checker.check_claim(claim, evidence_items)
            details.append(result)
            
            if result.status == "SUPPORTED":
                supported_count += 1
            elif result.status == "UNSUPPORTED":
                unsupported_count += 1
            else:
                uncertain_count += 1
                
        # factuality_score = supported / total (with uncertain weighted at 0.5)
        total = len(claims)
        score = (supported_count + 0.5 * uncertain_count) / total if total > 0 else 1.0
        
        return FactualityReport(
            claims=claims,
            supported_count=supported_count,
            unsupported_count=unsupported_count,
            uncertain_count=uncertain_count,
            factuality_score=score,
            details=details
        )
