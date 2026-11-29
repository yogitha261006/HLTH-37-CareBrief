from dataclasses import dataclass
from typing import List, Dict, Any
from src.verification.claim_extractor import Claim
from src.evidence.schema import EvidenceItem

try:
    from sentence_transformers import SentenceTransformer
    from sklearn.metrics.pairwise import cosine_similarity
    HAS_SENTENCE_TRANSFORMERS = True
except ImportError:
    HAS_SENTENCE_TRANSFORMERS = False

@dataclass
class ClaimVerificationResult:
    claim: Claim
    status: str  # SUPPORTED, UNSUPPORTED, UNCERTAIN
    confidence: float
    evidence_ids: List[str]
    explanation: str

class EvidenceChecker:
    """Checks if claims are supported by evidence."""
    def __init__(self, supported_threshold: float = 0.75, unsupported_threshold: float = 0.4):
        self.supported_threshold = supported_threshold
        self.unsupported_threshold = unsupported_threshold
        self.model = None
        
        if HAS_SENTENCE_TRANSFORMERS:
            try:
                self.model = SentenceTransformer('all-MiniLM-L6-v2')
            except Exception:
                self.model = None
                
    def check_claim(self, claim: Claim, evidence: List[EvidenceItem]) -> ClaimVerificationResult:
        if not evidence:
            return ClaimVerificationResult(
                claim=claim,
                status="UNSUPPORTED",
                confidence=1.0,
                evidence_ids=[],
                explanation="No evidence provided."
            )
            
        best_score = 0.0
        best_evidence_ids = []
        
        if self.model is not None:
            # Use semantic similarity
            claim_emb = self.model.encode([claim.text])
            evidence_texts = [e.text for e in evidence]
            evidence_embs = self.model.encode(evidence_texts)
            
            similarities = cosine_similarity(claim_emb, evidence_embs)[0]
            
            for idx, score in enumerate(similarities):
                if score > best_score:
                    best_score = float(score)
                    best_evidence_ids = [evidence[idx].evidence_id]
                elif score == best_score and score > 0:
                    best_evidence_ids.append(evidence[idx].evidence_id)
        else:
            # Fallback to keyword overlap
            claim_words = set(claim.text.lower().split())
            if not claim_words:
                best_score = 0.0
            else:
                for item in evidence:
                    item_words = set(item.text.lower().split())
                    overlap = len(claim_words.intersection(item_words))
                    score = overlap / len(claim_words)
                    if score > best_score:
                        best_score = score
                        best_evidence_ids = [item.evidence_id]
                        
        if best_score >= self.supported_threshold:
            status = "SUPPORTED"
            explanation = f"Supported by evidence with score {best_score:.2f}."
        elif best_score < self.unsupported_threshold:
            status = "UNSUPPORTED"
            explanation = f"Not supported by any evidence. Max score: {best_score:.2f}."
        else:
            status = "UNCERTAIN"
            explanation = f"Partial support found. Score: {best_score:.2f}."
            
        return ClaimVerificationResult(
            claim=claim,
            status=status,
            confidence=best_score,
            evidence_ids=best_evidence_ids,
            explanation=explanation
        )
