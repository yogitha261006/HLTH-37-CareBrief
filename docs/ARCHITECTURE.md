# System Architecture

This document describes the architectural design of the HLTH-37 Capstone Project.

## System Overview

The system is designed to ingest clinical discharge notes, process them to generate a clinical hospital course summary (O2), and translate that summary into simplified, patient-facing instructions (O3). A critical component of this system is the Safety Gate, which ensures factual consistency before presenting the output to the end user.

```mermaid
graph TD
    A[Clinical Note Input] --> B(Data Layer / Fixture)
    B --> C{O2: Hospital Course Summarization}
    C -->|Extractive| D(TextRank)
    C -->|Generative| E(distilBART)
    D --> F[Clinical Summary]
    E --> F
    F --> G{O3: Patient Instructions}
    G --> H(Jargon Detection & Simplification)
    H --> I[Simplified Text]
    F --> J(Safety Gate / NLI)
    I --> J
    J --> K{Decision: ACCEPT / REVIEW / ABSTAIN}
    K -->|ACCEPT| L[Frontend / End User]
    K -->|REVIEW| M[Human in the Loop]
    K -->|ABSTAIN| N[Fallback / Error]
```

## Component Architecture

1.  **Data Layer:** Handles loading credentials, securely fetching PhysioNet data, or falling back to a synthetic fixture (`O1`) for development and testing.
2.  **O2 Reference Systems:** Contains two summarization pipelines.
    *   **Extractive:** Uses `TextRank` and `spaCy` to extract key sentences.
    *   **Generative:** Uses `distilBART` (HuggingFace) to generate abstractive summaries.
3.  **O3 Patient Translation:** Takes the clinical summary and applies iterative readability simplification using `textstat` and jargon replacement.
4.  **Verification / Safety Gate:** Uses an NLI model (`cross-encoder/nli-deberta-v3-small`) to verify that the generated summary and simplified instructions are entailed by the source text, preventing hallucinations.
5.  **API (FastAPI):** Exposes asynchronous REST endpoints for analysis, generation, and verification.
6.  **Frontend (React/Vite):** Provides a UI for clinicians and patients to interact with the system, highlighting jargon and displaying the safety gate status.

## Data Flow Pipeline

1.  Client sends POST request with raw clinical text to `/api/v1/analyze`.
2.  FastAPI routes the text to the selected O2 model.
3.  O2 model produces a clinical summary.
4.  O3 pipeline processes the clinical summary, identifying jargon and rewriting sentences until the Flesch-Kincaid score is ≤ 8.0.
5.  Safety Gate compares the O3 output against the original raw text.
6.  If Entailment > threshold, return ACCEPT. If Contradiction > threshold, return ABSTAIN. Otherwise, REVIEW.
7.  Response is sent to the client.

## Technology Decisions & Rationale

*   **FastAPI:** High performance, asynchronous, automatic OpenAPI documentation.
*   **distilBART:** Lightweight generative model suitable for CPU/edge inference without requiring massive GPU resources like Llama 3 or GPT-4.
*   **DeBERTa-v3 NLI:** State-of-the-art entailment checking for clinical safety.
*   **React + Vite:** Fast, modern frontend tooling.

## Deployment Architecture

The application is containerized using Docker.
*   `Dockerfile` builds a single container containing the Python FastAPI backend.
*   Frontend static files can be served directly via FastAPI or a separate Nginx container in production.
*   Models are downloaded and cached during the Docker build process or on first startup.
