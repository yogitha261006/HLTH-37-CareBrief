import re
from typing import Dict, List, Tuple
from .schema import EvidenceItem, EvidenceCollection

def extract_events(parsed_sections: Dict[str, str]) -> EvidenceCollection:
    """Extract clinical events by category from parsed sections."""
    collection = EvidenceCollection()
    item_counter = 1
    
    category_mappings = {
        "DIAGNOSES": [r"diagnos(is|es)", r"condition"],
        "MEDICATIONS": [r"medication", r"mg", r"tablet"],
        "PROCEDURES": [r"procedure", r"surgery", r"operation"],
        "LABS": [r"lab", r"test", r"level"],
        "IMAGING": [r"x-ray", r"mri", r"ct scan", r"ultrasound"]
    }
    
    for section_name, content in parsed_sections.items():
        sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+', content) if s.strip()]
        current_idx = 0
        
        for sentence in sentences:
            sent_start = content.find(sentence, current_idx)
            sent_end = sent_start + len(sentence)
            
            for category, patterns in category_mappings.items():
                for pattern in patterns:
                    if re.search(pattern, sentence, re.IGNORECASE):
                        item = EvidenceItem(
                            id=f"EVT-{item_counter:04d}",
                            category=category,
                            text=sentence,
                            source_section=section_name,
                            source_span=(sent_start, sent_end)
                        )
                        collection.items.append(item)
                        item_counter += 1
                        break
            
            current_idx = sent_end
            
    return collection
