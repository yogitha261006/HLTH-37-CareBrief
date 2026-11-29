from datetime import datetime
from typing import List, Optional, Dict
from pydantic import BaseModel, Field

class DischargeRecord(BaseModel):
    hadm_id: int
    subject_id: int
    discharge_notes: str = Field(min_length=10)
    brief_hospital_course: str
    discharge_instructions: str
    
    admission_date: Optional[datetime] = None
    discharge_date: Optional[datetime] = None
    diagnosis_list: Optional[List[str]] = None

class ValidationResult(BaseModel):
    is_valid: bool
    errors: List[str] = Field(default_factory=list)

class DatasetValidationReport(BaseModel):
    total_records: int
    valid_records: int
    invalid_records: int
    errors_by_hadm_id: Dict[int, List[str]]

class DatasetManifest(BaseModel):
    version: str
    record_count: int
    dataset_hash: str
    generation_date: datetime = Field(default_factory=datetime.utcnow)
    preprocessing_config: Dict[str, str] = Field(default_factory=dict)
