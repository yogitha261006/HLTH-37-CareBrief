#!/usr/bin/env python3
import os
import argparse
import json
import dataclasses
from pathlib import Path

# Add project root to sys.path if needed
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.o2_reference.pipeline import O2Pipeline

class EnhancedJSONEncoder(json.JSONEncoder):
    def default(self, o):
        if dataclasses.is_dataclass(o):
            return dataclasses.asdict(o)
        return super().default(o)

def parse_args():
    parser = argparse.ArgumentParser(description="Run O2 Reference Pipeline")
    parser.add_argument("--config", type=str, default="configs/o2.yaml", help="Path to O2 config YAML")
    parser.add_argument("--split", type=str, default="test", help="Dataset split to run on (e.g. train, val, test)")
    parser.add_argument("--output-dir", type=str, default=None, help="Override output directory")
    parser.add_argument("--baseline", type=str, choices=["a", "b", "both"], default="b", help="Which baseline to run")
    parser.add_argument("--input-file", type=str, help="Path to input JSON/JSONL file (optional)")
    return parser.parse_args()

def load_data(args) -> list:
    """Load sample data for demonstration."""
    if args.input_file and os.path.exists(args.input_file):
        with open(args.input_file, 'r', encoding='utf-8') as f:
            if args.input_file.endswith('.jsonl'):
                return [json.loads(line) for line in f]
            else:
                return json.load(f)
                
    # Mock data if no file provided
    print(f"No input file provided, using mock data for split: {args.split}")
    return [
        {
            "id": "rec_001",
            "text": "Patient is a 55-year-old male presenting with severe chest pain. Diagnosed with acute myocardial infarction. Prescribed Aspirin and sent for emergency angioplasty.",
            "summary": "55yo male with acute MI treated with Aspirin and angioplasty."
        },
        {
            "id": "rec_002",
            "text": "Patient has a history of type 2 diabetes and hypertension. Current symptoms include dizziness and blurred vision. Blood pressure is 160/95. Adjusting Lisinopril dosage.",
            "summary": "Patient with T2DM and hypertension presents with dizziness and blurred vision; Lisinopril dosage adjusted due to high BP."
        }
    ]

def main():
    args = parse_args()
    
    # 1. Initialize Pipeline
    print(f"Initializing O2 Pipeline with config: {args.config}")
    pipeline = O2Pipeline(config_path=args.config)
    
    # Override output dir if specified
    out_dir = args.output_dir or pipeline.config.output_dir
    os.makedirs(out_dir, exist_ok=True)
    
    # 2. Load Data
    records = load_data(args)
    print(f"Loaded {len(records)} records.")
    
    # 3. Run Pipeline
    print(f"Running baseline {args.baseline}...")
    
    # Ensure mock models are used for this script if not specified otherwise
    if "USE_MOCK_MODELS" not in os.environ:
        os.environ["USE_MOCK_MODELS"] = "true"
        print("Set USE_MOCK_MODELS=true for testing.")
        
    results = pipeline.process_batch(records, baseline=args.baseline)
    
    # 4. Save Results
    out_file = os.path.join(out_dir, f"results_{args.baseline}_{args.split}.json")
    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, cls=EnhancedJSONEncoder, indent=2)
        
    print(f"Saved results to {out_file}")
    
    # 5. Print Summary Statistics
    if results:
        print("\n--- Summary Statistics ---")
        if args.baseline == "both":
            print(f"Successfully processed {len(results)} pairs of results.")
            for i, (res_a, res_b) in enumerate(results[:2]):
                print(f"Record {res_a.record_id}:")
                print(f"  A Latency: {res_a.latency_ms:.2f}ms")
                print(f"  B Latency: {res_b.latency_ms:.2f}ms")
        else:
            avg_latency = sum(r.latency_ms for r in results) / len(results)
            print(f"Total processed: {len(results)}")
            print(f"Average latency: {avg_latency:.2f} ms")
            print(f"Model used: {results[0].model_name} (v{results[0].model_version})")

if __name__ == "__main__":
    main()
