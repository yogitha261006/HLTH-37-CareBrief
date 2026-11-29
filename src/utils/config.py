import os
from pathlib import Path
from typing import Any, Dict, Optional
import yaml
from pydantic import Field
from pydantic_settings import BaseSettings

class LoggingConfig(BaseSettings):
    level: str = "INFO"
    redact_phi: bool = True

class ModelConfig(BaseSettings):
    name: str = "default-model"
    max_length: int = 512

class Settings(BaseSettings):
    logging: LoggingConfig = Field(default_factory=LoggingConfig)
    model: ModelConfig = Field(default_factory=ModelConfig)
    data_dir: Path = Path("data")
    
    @classmethod
    def load(cls, config_name: str = "default", config_dir: str = "configs") -> "Settings":
        """Load configuration from a YAML file, with environment variable overrides."""
        config_path = Path(config_dir) / f"{config_name}.yaml"
        config_data: Dict[str, Any] = {}
        if config_path.exists():
            with open(config_path, "r") as f:
                config_data = yaml.safe_load(f) or {}
                
        return cls(**config_data)
