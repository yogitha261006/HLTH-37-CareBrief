from dataclasses import dataclass
from typing import List, Dict, Any, Set
from src.evidence.schema import EvidenceCollection, EvidenceItem

@dataclass
class CompletenessReport:
    source_events: int
    covered_events: int
    missing_events: int
    critical_missing: int
    completeness_score: float
    critical_completeness_score: float
    details: List[Dict[str, Any]]

class CompletenessChecker:
    """Clinical-event completeness checking."""
    def __init__(self, similarity_threshold: float = 0.6):
        self.similarity_threshold = similarity_threshold
        self.critical_categories = {'medications', 'diagnoses', 'follow_up', 'warnings'}
        
        try:
            from sentence_transformers import SentenceTransformer
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
        except Exception:
            self.model = None
            
    def _is_critical(self, item: EvidenceItem) -> bool:
        if not hasattr(item, 'metadata') or not item.metadata:
            return False
        category = item.metadata.get('category', '')
        return category in self.critical_categories
        
    def check_completeness(self, generated_text: str, source_evidence: EvidenceCollection) -> CompletenessReport:
        evidence_items = source_evidence.items if source_evidence and hasattr(source_evidence, 'items') else []
        
        if not evidence_items:
            return CompletenessReport(
                source_events=0, covered_events=0, missing_events=0, critical_missing=0,
                completeness_score=1.0, critical_completeness_score=1.0, details=[]
            )
            
        covered_events = 0
        critical_missing = 0
        critical_total = 0
        critical_covered = 0
        details = []
        
        # Simple lowercase text check as base
        gen_text_lower = generated_text.lower()
        
        if self.model is not None:
            from sklearn.metrics.pairwise import cosine_similarity
            gen_sentences = [s.strip() for s in generated_text.split('.') if s.strip()]
            gen_embs = self.model.encode(gen_sentences) if gen_sentences else []
            
        for item in evidence_items:
            is_critical = self._is_critical(item)
            if is_critical:
                critical_total += 1
                
            is_covered = False
            score = 0.0
            
            # Keyword/overlap check
            item_words = set(item.text.lower().split())
            gen_words = set(gen_text_lower.split())
            if item_words and len(item_words.intersection(gen_words)) / len(item_words) > 0.5:
                is_covered = True
                score = 0.8
                
            # Semantic check if model available
            if not is_covered and self.model is not None and gen_embs is not None and len(gen_embs) > 0:
                item_emb = self.model.encode([item.text])
                similarities = cosine_similarity(item_emb, gen_embs)[0]
                max_sim = float(max(similarities)) if len(similarities) > 0 else 0.0
                if max_sim >= self.similarity_threshold:
                    is_covered = True
                    score = max_sim
                    
            if is_covered:
                covered_events += 1
                if is_critical:
                    critical_covered += 1
            else:
                if is_critical:
                    critical_missing += 1
                    
            details.append({
                "evidence_id": item.evidence_id,
                "text": item.text,
                "is_critical": is_critical,
                "is_covered": is_covered,
                "coverage_score": score
            })
            
        total = len(evidence_items)
        missing_events = total - covered_events
        
        comp_score = covered_events / total if total > 0 else 1.0
        crit_comp_score = critical_covered / critical_total if critical_total > 0 else 1.0
        
        return CompletenessReport(
            source_events=total,
            covered_events=covered_events,
            missing_events=missing_events,
            critical_missing=critical_missing,
            completeness_score=comp_score,
            critical_completeness_score=crit_comp_score,
            details=details
        )
