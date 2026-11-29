import re
from typing import List
from .schema import EvidenceCollection

def order_events(collection: EvidenceCollection) -> EvidenceCollection:
    """Chronologically order events based on temporal references."""
    
    def extract_time(text: str) -> int:
        if re.search(r'admission', text, re.IGNORECASE):
            return 0
        if re.search(r'discharge', text, re.IGNORECASE):
            return 9999
            
        day_match = re.search(r'day (\d+)', text, re.IGNORECASE)
        if day_match:
            return int(day_match.group(1))
            
        return 5000
        
    sorted_items = sorted(collection.items, key=lambda x: extract_time(x.text))
    
    return EvidenceCollection(items=sorted_items)
