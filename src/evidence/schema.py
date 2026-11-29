from typing import List, Dict, Tuple, Optional
from datetime import datetime
from pydantic import BaseModel, Field

class EvidenceItem(BaseModel):
    id: str
    category: str
    text: str
    source_section: str
    source_span: Tuple[int, int]
    confidence: float = 1.0
    timestamp_info: Optional[str] = None

class EvidenceCollection(BaseModel):
    items: List[EvidenceItem] = Field(default_factory=list)
    
    def get_by_id(self, item_id: str) -> Optional[EvidenceItem]:
        for item in self.items:
            if item.id == item_id:
                return item
        return None
        
    def get_by_category(self, category: str) -> List[EvidenceItem]:
        return [item for item in self.items if item.category == category]

class ClaimEvidenceMapping(BaseModel):
    claim_text: str
    evidence_ids: List[str]
