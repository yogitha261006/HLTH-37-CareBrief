import argparse
import json
import os
import sys

from src.o3_patient.pipeline import O3Pipeline

def parse_args():
    parser = argparse.ArgumentParser(description="Run O3 Patient Instruction Pipeline")
    parser.add_argument("--config", type=str, default="configs/o3.yaml", help="Path to config file")
    parser.add_argument("--split", type=str, default="test", help="Data split to run on")
    parser.add_argument("--output-dir", type=str, default="artifacts/predictions/o3/", help="Output directory")
    return parser.parse_args()

def main():
    args = parse_args()
    
    os.makedirs(args.output_dir, exist_ok=True)
    
    # Mock data loading for now
    data = [
        {"id": "1", "text": "Patient presents with acute myocardial infarction. Prescribed Aspirin."},
        {"id": "2", "text": "Patient has severe hypertension and bilateral lower extremity edema."}
    ]
    
    pipeline = O3Pipeline()
    results = []
    
    for record in data:
        # Mock O2 summary and evidence
        o2_summary = f"Summary of {record['text']}"
        evidence = None
        
        try:
            o3_result = pipeline.run(record, o2_summary, evidence)
            
            result_dict = {
                "id": record["id"],
                "instructions": o3_result.instructions,
                "factuality_check": o3_result.factuality_check,
                "latency_ms": o3_result.latency_ms,
                "readability": {
                    "grade": o3_result.readability_report.flesch_kincaid_grade,
                    "ease": o3_result.readability_report.flesch_reading_ease
                },
                "jargon_density": o3_result.jargon_report.jargon_density
            }
            results.append(result_dict)
            print(f"Processed record {record['id']}")
            
        except Exception as e:
            print(f"Error processing record {record['id']}: {e}", file=sys.stderr)
            
    output_path = os.path.join(args.output_dir, f"o3_results_{args.split}.json")
    with open(output_path, "w") as f:
        json.dump(results, f, indent=2)
        
    print(f"Saved {len(results)} results to {output_path}")

if __name__ == "__main__":
    main()
