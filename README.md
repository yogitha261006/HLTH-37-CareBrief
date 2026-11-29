# HLTH-37: Clinical Discharge Summarization & Patient Translation

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.11-blue.svg)

HLTH-37 is an integrated NLP system designed to process complex clinical discharge notes, generate concise hospital course summaries, and translate those summaries into patient-friendly instructions with guaranteed reading-level constraints and safety verification.

## Architecture Overview

The system implements a multi-stage pipeline:
1.  **O2 Reference Systems:** Generates clinical summaries using both an extractive baseline (TextRank) and a generative model (distilBART).
2.  **O3 Patient Translation:** Applies iterative jargon replacement and sentence simplification to achieve a target Flesch-Kincaid reading level (≤ 8.0).
3.  **Safety Gate:** An autonomous NLI (Natural Language Inference) layer that checks for hallucinations, outputting `ACCEPT`, `REVIEW`, or `ABSTAIN`.

## Key Features
*   **Dual-Model Summarization:** Compares factual extraction against abstractive generation.
*   **Automated Readability Control:** Iterative rewriting to guarantee patient comprehension.
*   **Anti-Hallucination Gate:** DeBERTa-based entailment checking prevents dangerous medical fabrications.
*   **Synthetic Fixture Fallback:** Run the entire system out-of-the-box without requiring credentialed PHI access.

## Quick Start Guide

### Installation
Ensure you have Python 3.11 installed.

```bash
# Clone the repository
git clone https://github.com/your-org/HLTH-37.git
cd HLTH-37

# Set up virtual environment
python3.11 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Dataset Requirements
By default, the system runs on a **Synthetic Fixture** (10 generated patients).
To use the real **PhysioNet Discharge Me! v1.3** dataset:
1. Obtain credentialed access from PhysioNet.
2. Download the data to `data/physionet/`.
3. Set the environment variable `DATA_MODE=physionet`.

### Configuration
Create a `.env` file in the root directory:
```env
DATA_MODE=fixture
LOG_LEVEL=INFO
```

## Running the Application

### 1. API Server
```bash
uvicorn src.api.main:app --reload
```
The API documentation will be available at `http://localhost:8000/docs`.

### 2. Frontend (React/Vite)
```bash
cd frontend
npm install
npm run dev
```

### 3. Automated Evaluation (O5 Harness)
Run the KPI evaluation harness against the synthetic fixture:
```bash
python -m src.evaluation.harness
```

### 4. Tests
```bash
pytest tests/
```

## Project Structure
```
HLTH-37/
├── docs/                 # Extensive documentation (Architecture, Safety, etc.)
├── src/
│   ├── api/              # FastAPI routes and server
│   ├── data/             # Data loaders and synthetic fixture
│   ├── o2_reference/     # Extractive and Generative summarization models
│   ├── o3_patient/       # Jargon detection and simplification logic
│   ├── safety/           # NLI Safety Gate (ACCEPT/REVIEW/ABSTAIN)
│   ├── evaluation/       # Metrics and automated harness
│   └── utils/            # Shared utilities (logging, seeds)
├── tests/                # Unit and negative tests
├── frontend/             # React UI
├── scripts/              # Helper scripts
└── pyproject.toml        # Dependencies
```

## Limitations & Disclaimer
> **⚠ CLINICAL SAFETY WARNING ⚠**
> This system is a research prototype. It does **NOT** provide medical diagnoses, prescribe treatments, or replace the judgment of a qualified healthcare professional. The generative models may hallucinate information. Do not use this software in a production clinical setting without rigorous independent validation.

## License
MIT License. See `LICENSE` for details.
