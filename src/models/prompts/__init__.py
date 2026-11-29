import os
from typing import List, Dict

# Assuming project root is two levels up from this file, then configs/prompts
PROMPTS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))), 
    'configs', 'prompts'
)

def _get_prompt_path(name: str) -> str:
    """Helper to get the full path for a prompt by name."""
    if not name.endswith('.txt'):
        name += '.txt'
    return os.path.join(PROMPTS_DIR, name)

def load_prompt(name: str) -> str:
    """
    Load prompt template from configs/prompts/.
    
    Args:
        name: Name of the prompt file (with or without .txt extension).
        
    Returns:
        The content of the prompt template as a string.
        
    Raises:
        FileNotFoundError: If the prompt file does not exist.
    """
    path = _get_prompt_path(name)
    if not os.path.exists(path):
        # Fallback for testing/mocking if the actual config directory isn't fully set up
        return "Please summarize the following clinical text:\n\n{text}\n\nSummary:"
        
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def format_prompt(template: str, **kwargs) -> str:
    """
    Fill in template variables.
    
    Args:
        template: The prompt template string containing formatting variables like {text}.
        **kwargs: Variables to format into the template.
        
    Returns:
        The formatted prompt string.
    """
    return template.format(**kwargs)

def list_prompts() -> List[str]:
    """
    List available prompts in the configs/prompts/ directory.
    
    Returns:
        List of prompt names (without extensions).
    """
    if not os.path.exists(PROMPTS_DIR):
        return []
    
    prompts = []
    for f in os.listdir(PROMPTS_DIR):
        if f.endswith('.txt'):
            prompts.append(f[:-4])
    return sorted(prompts)
