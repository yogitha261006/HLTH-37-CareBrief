import json
from abc import ABC, abstractmethod
from pathlib import Path
from typing import List, Dict, Any

from .schema import DischargeRecord

class DatasetLoader(ABC):
    @abstractmethod
    def load(self) -> List[DischargeRecord]:
        """Load and return a list of discharge records."""
        pass

class FixtureLoader(DatasetLoader):
    def __init__(self, filepath: str = "data/fixtures/fixture_records.json"):
        self.filepath = Path(filepath)

    def load(self) -> List[DischargeRecord]:
        if not self.filepath.exists():
            return []
        with open(self.filepath, "r") as f:
            data = json.load(f)
        return [DischargeRecord(**record) for record in data]

class PhysioNetLoader(DatasetLoader):
    """
    Loads data from PhysioNet MIMIC-IV format.
    Expects data/raw/ to contain CSV files (e.g., admissions.csv, noteevents.csv).
    """
    def __init__(self, data_dir: str = "data/raw"):
        self.data_dir = Path(data_dir)

    def load(self) -> List[DischargeRecord]:
        # Stub for PhysioNet loader which would normally read large CSVs
        # returning empty list for now as actual implementation requires pandas and the data
        return []

def get_loader(mode: str, path: str = "") -> DatasetLoader:
    if mode == "fixture":
        return FixtureLoader(path) if path else FixtureLoader()
    elif mode == "physionet":
        return PhysioNetLoader(path) if path else PhysioNetLoader()
    else:
        raise ValueError(f"Unknown loader mode: {mode}")
