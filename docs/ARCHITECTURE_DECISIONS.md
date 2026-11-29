# Architecture Decision Records (ADRs)

This document tracks significant architectural decisions made during the development of HLTH-37.

## ADR-001: Model Selection (Generative O2)
*   **Status:** Accepted
*   **Context:** We need a model to generate abstractive summaries of clinical hospital courses.
*   **Decision:** We selected `distilBART` (specifically `sshleifer/distilbart-cnn-12-6`) over large language models (LLMs) like GPT-4 or Llama 3.
*   **Rationale:** `distilBART` is small enough to run locally without specialized GPU hardware (important for healthcare environments), is deterministic, avoids vendor lock-in with closed APIs, and circumvents the massive PHI data sharing agreements required to send patient data to OpenAI.

## ADR-002: Evidence-First Architecture
*   **Status:** Accepted
*   **Context:** How to baseline the generative model.
*   **Decision:** We implemented an extractive `TextRank` baseline as the primary reference system alongside the generative model.
*   **Rationale:** Extractive summarization guarantees 100% factuality because it merely lifts existing sentences. This provides a safe, verifiable baseline to compare the generative model against and acts as a degraded-mode fallback.

## ADR-003: Safety Gate Design
*   **Status:** Accepted
*   **Context:** Generative models hallucinate.
*   **Decision:** Implement an autonomous `ACCEPT/REVIEW/ABSTAIN` gate using a DeBERTa-based Natural Language Inference (NLI) model.
*   **Rationale:** By explicitly checking if the output is entailed by the input, we decouple generation from verification. The discrete ternary output forces the UI to handle uncertainty explicitly.

## ADR-004: Reading-Level Control Approach
*   **Status:** Accepted
*   **Context:** Need to ensure patient instructions are readable.
*   **Decision:** Use an iterative simplification loop with `textstat` calculating the Flesch-Kincaid Grade Level, paired with a dictionary-based jargon replacement.
*   **Rationale:** An iterative loop guarantees the final output mathematically meets the ≤ 8.0 grade level requirement, whereas zero-shot prompting of a generative model often fails to strictly adhere to reading level constraints.

## ADR-005: Synthetic Fixture for Development
*   **Status:** Accepted
*   **Context:** PhysioNet data requires a lengthy credentialing process and cannot be committed to Git.
*   **Decision:** Create 10 purely synthetic discharge notes as a development fixture (O1).
*   **Rationale:** Enables immediate onboarding, CI/CD pipeline execution, and public demonstration of the architecture without violating HIPAA or PhysioNet DUAs.
