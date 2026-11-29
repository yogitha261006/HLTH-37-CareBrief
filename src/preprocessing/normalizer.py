import re

def normalize_text(text: str) -> str:
    """Fix encoding issues, normalize whitespace, remove control chars, and PHI markers."""
    if not text:
        return ""
    
    # Remove control characters
    text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]', '', text)
    
    # Normalize whitespace (replace multiple spaces with single space)
    text = re.sub(r' +', ' ', text)
    
    # Replace multiple newlines with a single newline (keeping paragraph structure)
    text = re.sub(r'\n+', '\n', text)
    
    # Remove MIMIC-style PHI markers
    text = re.sub(r'\[\*\*.*?\*\*\]', '', text)
    
    return text.strip()
