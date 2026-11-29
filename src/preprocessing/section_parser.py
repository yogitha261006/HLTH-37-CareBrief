import re
from typing import Dict

SECTION_HEADERS = [
    r"CHIEF COMPLAINT:",
    r"HISTORY OF PRESENT ILLNESS:",
    r"HOSPITAL COURSE:",
    r"MEDICATIONS ON ADMISSION:",
    r"DISCHARGE MEDICATIONS:",
    r"MEDICATIONS:",
    r"LABS:",
    r"LABORATORY STUDIES:",
    r"IMAGING:",
    r"DISCHARGE CONDITION:",
    r"FOLLOW-UP:",
    r"DISCHARGE INSTRUCTIONS:"
]

def parse_sections(text: str) -> Dict[str, str]:
    """Detect and parse common clinical note sections."""
    if not text:
        return {}
        
    sections = {}
    
    header_pattern = re.compile(r'^(' + '|'.join(SECTION_HEADERS) + r')', re.IGNORECASE | re.MULTILINE)
    
    matches = list(header_pattern.finditer(text))
    
    if not matches:
        return {"UNKNOWN": text.strip()}
        
    for i, match in enumerate(matches):
        header = match.group(1).strip().strip(':').upper()
        start_idx = match.end()
        end_idx = matches[i+1].start() if i + 1 < len(matches) else len(text)
        
        content = text[start_idx:end_idx].strip()
        sections[header] = content
        
    return sections
