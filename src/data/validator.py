from typing import List, Dict
from pydantic import ValidationError
from .schema import DischargeRecord, ValidationResult, DatasetValidationReport

def validate_record(record_dict: dict) -> ValidationResult:
    try:
        DischargeRecord(**record_dict)
        return ValidationResult(is_valid=True)
    except ValidationError as e:
        errors = [f"{err['loc'][0]}: {err['msg']}" for err in e.errors()]
        return ValidationResult(is_valid=False, errors=errors)

def validate_dataset(records: List[dict]) -> DatasetValidationReport:
    total = len(records)
    valid = 0
    errors_by_hadm_id: Dict[int, List[str]] = {}
    seen_hadm_ids = set()

    for idx, record in enumerate(records):
        hadm_id = record.get("hadm_id", -idx)
        if hadm_id in seen_hadm_ids:
            errors_by_hadm_id[hadm_id] = ["Duplicate hadm_id"]
            continue
        
        seen_hadm_ids.add(hadm_id)
        
        res = validate_record(record)
        if res.is_valid:
            valid += 1
        else:
            errors_by_hadm_id[hadm_id] = res.errors
            
    return DatasetValidationReport(
        total_records=total,
        valid_records=valid,
        invalid_records=total - valid,
        errors_by_hadm_id=errors_by_hadm_id
    )
