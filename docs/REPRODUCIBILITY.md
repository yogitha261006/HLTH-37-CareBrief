# Reproducibility Guide

To ensure scientific rigor, all experiments and metrics in the HLTH-37 project can be reproduced from scratch.

## Environment Setup
The project uses `pip` and a `requirements.txt` file (or `pyproject.toml`) for dependency management. Python 3.11 is required.

```bash
# Create a virtual environment
python3.11 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Dependency Pinning
All primary dependencies must be pinned to exact versions in `requirements.txt` to prevent silent breakage due to upstream library updates (e.g., `transformers==4.35.0`, `torch==2.1.0`).

## Seed Handling
To ensure deterministic outputs during evaluation, global random seeds are set before running the automated harness.
See `src/utils/seed.py`.
```python
import torch
import random
import numpy as np

def set_all_seeds(seed=42):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
```

## Data Fixture Setup
By default, the system runs using the synthetic fixture (`O1`).
No authentication is required to run the pipeline on the fixture.

## Exact Commands to Reproduce Metrics
Run the evaluation harness:
```bash
python -m src.evaluation.harness --dataset fixture --seed 42 --output results.json
```
This command will process the 10 synthetic records, run both O2 models, apply O3 simplification, evaluate against the Safety Gate, and output the KPIs to `results.json`.
