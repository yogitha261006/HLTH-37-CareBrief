import json
import hashlib
from pathlib import Path
from datetime import datetime
from typing import List, Dict

from .schema import DischargeRecord, DatasetManifest

def generate_hash(records: List[DischargeRecord]) -> str:
    sorted_records = sorted(records, key=lambda x: x.hadm_id)
    records_str = "".join([f"{r.hadm_id}{r.subject_id}{len(r.discharge_notes)}" for r in sorted_records])
    return hashlib.sha256(records_str.encode()).hexdigest()

def generate_manifest(
    records: List[DischargeRecord],
    version: str,
    preprocessing_config: Dict[str, str],
    output_dir: str = "data/manifests"
) -> DatasetManifest:
    manifest = DatasetManifest(
        version=version,
        record_count=len(records),
        dataset_hash=generate_hash(records),
        preprocessing_config=preprocessing_config
    )
    
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    
    filename = out_path / f"manifest_v{version}_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.json"
    
    with open(filename, "w") as f:
        json.dump(manifest.model_dump(mode='json'), f, indent=2)
        
    return manifest
