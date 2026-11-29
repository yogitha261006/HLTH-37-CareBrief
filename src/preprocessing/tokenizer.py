import re
from typing import List

try:
    import spacy
    nlp = spacy.load("en_core_web_sm")
except (ImportError, OSError):
    nlp = None

def segment_sentences(text: str) -> List[str]:
    """Segment clinical text into sentences."""
    if not text:
        return []
        
    if nlp is not None:
        doc = nlp(text)
        return [sent.text.strip() for sent in doc.sents if sent.text.strip()]
        
    text = re.sub(r'(?<!\w)(Dr|Mr|Mrs|Ms|Prof|mg|kg|ml|oz|lb|in|ft)\.', r'\1<DOT>', text)
    
    sentences = re.split(r'(?<=[.!?])\s+', text)
    
    sentences = [s.replace('<DOT>', '.') for s in sentences]
    
    return [s.strip() for s in sentences if s.strip()]
