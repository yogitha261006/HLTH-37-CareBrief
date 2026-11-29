from typing import List
from .schema import EvidenceCollection

def chunk_evidence(collection: EvidenceCollection, max_length: int = 512) -> List[str]:
    """Create coherent evidence chunks for model input."""
    chunks = []
    current_chunk = []
    current_len = 0
    
    for item in collection.items:
        item_text = f"[{item.id}] {item.category}: {item.text}"
        item_len = len(item_text)
        
        if current_len + item_len > max_length and current_chunk:
            chunks.append(" ".join(current_chunk))
            current_chunk = []
            current_len = 0
            
        current_chunk.append(item_text)
        current_len += item_len + 1
        
    if current_chunk:
        chunks.append(" ".join(current_chunk))
        
    return chunks
