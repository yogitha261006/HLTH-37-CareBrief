"""Script to reproduce all pipeline steps."""
import subprocess
import sys
from pathlib import Path

def run_script(script_name):
    print(f"\n--- Running {script_name} ---")
    base_dir = Path(__file__).resolve().parent
    script_path = base_dir / script_name
    if script_path.exists():
        subprocess.run([sys.executable, str(script_path)], check=True)
    else:
        print(f"Script {script_name} not found.")

def main():
    print("Reproducing complete pipeline...")
    run_script("build_fixture.py")
    run_script("run_demo.py")
    run_script("evaluate.py")
    run_script("run_negative_tests.py")
    print("\nAll reproduction steps complete.")

if __name__ == "__main__":
    main()
