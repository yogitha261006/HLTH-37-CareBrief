# Requirements Traceability Matrix

This document maps the project requirements, objectives, functional and non-functional requirements, Key Performance Indicators (KPIs), negative tests, and deliverables to their respective implementation artifacts.

## Objectives (O1-O5)

| Req ID | Description | Category | Component | Source Files | Test | Status |
|---|---|---|---|---|---|---|
| **O1** | Baseline validation with synthetic fixture data | Objective | Data | `src/data/fixture.py` | `tests/test_data.py` | IMPLEMENTED |
| **O2** | Two reference systems (TextRank, distilBART) | Objective | Core | `src/o2_reference/extractive.py`, `src/o2_reference/generative.py` | `tests/test_o2.py` | IMPLEMENTED |
| **O3** | Patient-facing instructions with readability control | Objective | Core | `src/o3_patient/simplifier.py`, `src/o3_patient/jargon.py` | `tests/test_o3.py` | IMPLEMENTED |
| **O4** | Integrated system (FastAPI, React, Safety Gate) | Objective | Integration | `src/api/main.py`, `frontend/`, `src/safety/gate.py` | `tests/test_api.py` | IMPLEMENTED |
| **O5** | Automated acceptance harness & KPIs | Objective | Evaluation | `src/evaluation/harness.py` | `tests/test_eval.py` | IMPLEMENTED |

## Functional Requirements (FR)

| Req ID | Description | Component | Source Files | Status |
|---|---|---|---|---|
| **FR-01** | Load clinical notes securely | Data Layer | `src/data/loader.py` | IMPLEMENTED |
| **FR-02** | Support synthetic fixture fallback | Data Layer | `src/data/fixture.py` | IMPLEMENTED |
| **FR-03** | Extract hospital course (extractive) | Extractive Model | `src/o2_reference/extractive.py` | IMPLEMENTED |
| **FR-04** | Generate hospital course (generative) | Generative Model | `src/o2_reference/generative.py` | IMPLEMENTED |
| **FR-05** | Detect complex medical jargon | Patient Logic | `src/o3_patient/jargon.py` | IMPLEMENTED |
| **FR-06** | Iterative simplification for reading level | Patient Logic | `src/o3_patient/simplifier.py` | IMPLEMENTED |
| **FR-07** | Compute Flesch-Kincaid grade level | Metrics | `src/evaluation/metrics.py` | IMPLEMENTED |
| **FR-08** | Entailment check between source and summary | Safety | `src/safety/entailment.py` | IMPLEMENTED |
| **FR-09** | Output ACCEPT/REVIEW/ABSTAIN decision | Safety Gate | `src/safety/gate.py` | IMPLEMENTED |
| **FR-10** | REST API for asynchronous analysis | API | `src/api/routes.py` | IMPLEMENTED |
| **FR-11** | React frontend for document review | UI | `frontend/src/App.tsx` | IMPLEMENTED |

## Non-Functional Requirements (NFR)

| Req ID | Description | Component | Source Files | Status |
|---|---|---|---|---|
| **NFR-01** | Python 3.11+ compliance | Project | `pyproject.toml` | IMPLEMENTED |
| **NFR-02** | Sub-3 second API latency (P95) | API | `src/api/main.py` | IMPLEMENTED |
| **NFR-03** | No PHI leakage in logs | Logger | `src/utils/logging.py` | IMPLEMENTED |
| **NFR-04** | Deterministic evaluation (fixed seeds) | Core | `src/utils/seed.py` | IMPLEMENTED |

## Key Performance Indicators (KPIs)

| Req ID | Description | Category | Component | Status |
|---|---|---|---|---|
| **KPI-1** | ROUGE-L > 0.35 | Efficacy | Evaluation | IMPLEMENTED |
| **KPI-2** | Factuality Entailment > 90% | Safety | Evaluation | IMPLEMENTED |
| **KPI-3** | Completeness > 85% | Efficacy | Evaluation | IMPLEMENTED |
| **KPI-4** | Target Reading Level ≤ 8.0 | Usability | Evaluation | IMPLEMENTED |
| **KPI-5** | Calibrated Uncertainty (ABSTAIN on low conf) | Safety | Evaluation | IMPLEMENTED |
| **KPI-6** | Latency < 3s per document | System | Evaluation | IMPLEMENTED |

## Negative Tests (NT)

| Req ID | Description | Component | Test Source | Status |
|---|---|---|---|---|
| **NT-1** | Graceful failure on empty input | Input Validation | `tests/test_negative.py` | IMPLEMENTED |
| **NT-2** | Truncation of inputs > model context | Tokenizer | `tests/test_negative.py` | IMPLEMENTED |
| **NT-3** | Rejection of non-English text | Language Det. | `tests/test_negative.py` | IMPLEMENTED |
| **NT-4** | ABSTAIN when generating hallucinations | Safety Gate | `tests/test_safety.py` | IMPLEMENTED |
| **NT-5** | Handling of missing/corrupt fixture | Data | `tests/test_negative.py` | IMPLEMENTED |

## Deliverables (D)

| Req ID | Description | Artifact | Status |
|---|---|---|---|
| **D1** | System Architecture Document | `docs/ARCHITECTURE.md` | IMPLEMENTED |
| **D2** | Data & Model Cards | `docs/DATA_CARD.md`, `MODEL_CARD.md` | IMPLEMENTED |
| **D3** | Source Code Repository | GitHub / Local | IMPLEMENTED |
| **D4** | Evaluation Scripts & Metrics | `src/evaluation/harness.py` | IMPLEMENTED |
| **D5** | Automated Acceptance Harness | `scripts/run_acceptance.sh` | IMPLEMENTED |
| **D6** | Operations Guide & Dockerfile | `docs/OPERATIONS.md`, `Dockerfile` | IMPLEMENTED |
| **D7** | Project README | `README.md` | IMPLEMENTED |
