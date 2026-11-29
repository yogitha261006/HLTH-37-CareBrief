import os
import yaml
from pydantic import BaseModel, Field
from typing import Dict, Any, Optional

class O2Config(BaseModel):
    """
    Configuration for the O2 Reference System.
    """
    # Extractive Baseline (A)
    extractive_max_sentences: int = Field(5, ge=1)
    extractive_min_sentences: int = Field(1, ge=1)
    extractive_relevance_threshold: float = Field(0.5, ge=0.0, le=1.0)
    
    # Generative Baseline (B)
    generative_model_name: str = Field("sshleifer/distilbart-cnn-12-6")
    generative_max_input_length: int = Field(1024, ge=1)
    generative_max_output_length: int = Field(150, ge=1)
    generative_num_beams: int = Field(4, ge=1)
    generative_temperature: float = Field(1.0, ge=0.0)
    
    # Pipeline Settings
    prompt_name: str = Field("o2_summary")
    seed: int = Field(42)
    output_dir: str = Field("artifacts/predictions/o2")

    @classmethod
    def load_from_yaml(cls, path: str) -> "O2Config":
        """
        Load configuration from a YAML file.
        """
        if not os.path.exists(path):
            # Return default config if file doesn't exist
            return cls()
            
        with open(path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
            
        if not data:
            return cls()
            
        # Optional: handle nested config structures if needed
        # Assuming flat or pulling from an 'o2' key
        o2_data = data.get('o2', data)
        return cls(**o2_data)
