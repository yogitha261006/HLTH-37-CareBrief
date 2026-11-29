import re
from dataclasses import dataclass
from typing import List, Optional

try:
    import spacy
except ImportError:
    spacy = None

@dataclass
class Claim:
    text: str
    claim_type: str
    source_sentence: str

class ClaimExtractor:
    """Extracts verifiable claims from generated text."""
    def __init__(self):
        self.nlp = None
        if spacy is not None:
            try:
                self.nlp = spacy.load("en_core_web_sm")
            except Exception:
                pass
                
    def extract_claims(self, text: str) -> List[Claim]:
        if not text or not text.strip():
            return []
            
        claims = []
        sentences = self._get_sentences(text)
        
        for sentence in sentences:
            if not sentence.strip():
                continue
                
            sentence_claims = self._extract_from_sentence(sentence)
            claims.extend(sentence_claims)
            
        return claims
        
    def _get_sentences(self, text: str) -> List[str]:
        if self.nlp:
            doc = self.nlp(text)
            return [sent.text.strip() for sent in doc.sents if sent.text.strip()]
        # Fallback regex for sentences
        sentences = re.split(r'(?<=[.!?])\s+', text)
        return [s.strip() for s in sentences if s.strip()]
        
    def _extract_from_sentence(self, sentence: str) -> List[Claim]:
        claims = []
        # Basic rule-based extraction as fallback/primary
        lower_sent = sentence.lower()
        
        # Medication claims
        if any(word in lower_sent for word in ['take', 'prescribe', 'dose', 'mg', 'tablet']):
            claims.append(Claim(text=sentence, claim_type="medication", source_sentence=sentence))
            
        # Diagnostic claims
        if any(word in lower_sent for word in ['diagnosed', 'diagnosis', 'disease', 'condition', 'syndrome']):
            claims.append(Claim(text=sentence, claim_type="diagnosis", source_sentence=sentence))
            
        # Procedure claims
        if any(word in lower_sent for word in ['surgery', 'operation', 'procedure', 'therapy']):
            claims.append(Claim(text=sentence, claim_type="procedure", source_sentence=sentence))
            
        # Finding claims
        if any(word in lower_sent for word in ['lab', 'test', 'result', 'showed', 'imaging', 'scan']):
            claims.append(Claim(text=sentence, claim_type="finding", source_sentence=sentence))
            
        # Instruction claims
        if any(word in lower_sent for word in ['should', 'must', 'recommend', 'advise', 'avoid']):
            claims.append(Claim(text=sentence, claim_type="instruction", source_sentence=sentence))
            
        # Temporal claims
        if any(word in lower_sent for word in ['yesterday', 'today', 'tomorrow', 'month', 'year', 'ago', 'daily']):
            claims.append(Claim(text=sentence, claim_type="temporal", source_sentence=sentence))
            
        if not claims:
            # Default to general claim type if nothing matched but sentence is substantial
            if len(sentence.split()) > 3:
                 claims.append(Claim(text=sentence, claim_type="general", source_sentence=sentence))
                 
        return claims
