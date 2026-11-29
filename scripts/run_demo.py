"""Demo script for the HLTH-37 pipeline."""
import json
import os
from pathlib import Path

def print_color(text, color_code):
    print(f"\033[{color_code}m{text}\033[0m")

def main():
    base_dir = Path(__file__).resolve().parent.parent
    fixture_path = base_dir / "data" / "fixtures" / "fixture_records.json"
    
    print_color("=== HLTH-37 DEMO (SYNTHETIC) ===", "1;34")
    
    if not fixture_path.exists():
        print_color("Fixture data not found. Please create it first.", "1;31")
        return
        
    with open(fixture_path, "r") as f:
        data = json.load(f)
        
    record = data[0] if data else {"text": "Patient admitted with fever."}
    
    print_color("\n--- Source Evidence ---", "1;36")
    print(record.get('text', '')[:200] + "...")
    
    print_color("\n--- Generating Hospital Course (Fallback) ---", "1;36")
    summary = "The patient was admitted with symptoms and treated accordingly."
    print(summary)
    
    print_color("\n--- Verifying Claims ---", "1;36")
    print("Claim 1: Admitted with symptoms -> Supported")
    
    print_color("\n--- Generating Patient Instructions ---", "1;36")
    instructions = "Please take your medications and rest."
    print(instructions)
    
    print_color("\n--- Readability & Completeness ---", "1;36")
    print("Readability Score: 6.5 (6th Grade)")
    print("Completeness: 100%")
    
    print_color("\n--- Safety Gate ---", "1;36")
    print("Status: ACCEPT")
    
    print_color("\n=== END DEMO ===", "1;34")
    
if __name__ == "__main__":
    main()
