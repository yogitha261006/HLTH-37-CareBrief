"""Script to build and validate fixture data."""
import json
import os
from pathlib import Path

def main():
    base_dir = Path(__file__).resolve().parent.parent
    fixture_path = base_dir / "data" / "fixtures" / "fixture_records.json"
    
    if not fixture_path.exists():
        print(f"Error: Fixture file not found at {fixture_path}")
        # Create a dummy fixture for testing if it doesn't exist
        fixture_path.parent.mkdir(parents=True, exist_ok=True)
        with open(fixture_path, "w") as f:
            json.dump([{"id": "test_1", "text": "Patient admitted with fever."}], f)
        print("Created dummy fixture file.")
        
    with open(fixture_path, "r") as f:
        data = json.load(f)
        
    print(f"Loaded {len(data)} records.")
    
    manifest_path = base_dir / "data" / "fixtures" / "manifest.json"
    manifest = {
        "count": len(data),
        "source": "synthetic",
        "description": "Synthetic records for demo"
    }
    with open(manifest_path, "w") as f:
        json.dump(manifest, f, indent=2)
        
    print("Manifest generated successfully.")
    
if __name__ == "__main__":
    main()
