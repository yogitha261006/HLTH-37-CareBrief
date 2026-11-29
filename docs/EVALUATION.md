# Evaluation Methodology

This document outlines the evaluation protocol for the HLTH-37 system, governed by the automated acceptance harness (O5) and defined Key Performance Indicators (KPIs).

## Key Performance Indicators (KPIs)

| KPI | Metric | Threshold | Methodology |
| :--- | :--- | :--- | :--- |
| **KPI-1** | Efficacy (ROUGE-L) | > 0.35 | Computes Longest Common Subsequence between generated summary and human reference. |
| **KPI-2** | Factuality (Entailment) | > 90% | Percentage of sentences in the output classified as 'Entailment' by the NLI DeBERTa model against the source text. |
| **KPI-3** | Completeness | > 85% | Recall-oriented metric assessing if key clinical entities (meds, diagnoses) from the source are present in the output. |
| **KPI-4** | Readability (Flesch-Kincaid) | ≤ 8.0 | Standard Flesch-Kincaid Grade Level calculated via `textstat`. |
| **KPI-5** | Calibration (Safety Gate) | Pass | The system must output ABSTAIN when injected with known hallucinations (Negative Test NT-4). |
| **KPI-6** | Latency | < 3s (P95) | End-to-end response time for a single document via the API. |

## Frozen Readability Rubric
In addition to the F-K score, qualitative evaluation uses a frozen 5-point rubric:
*   **5 - Excellent:** Easy for a layperson to read. Short sentences, active voice, medical terms defined.
*   **4 - Good:** Generally understandable, but contains minor complex phrasing.
*   **3 - Adequate:** Target reading level met, but flow is stilted or slightly confusing.
*   **2 - Poor:** Contains unexplained medical jargon that obscures meaning.
*   **1 - Unacceptable:** Reads like a clinical note. Too complex for a patient.

## Evaluation Protocol
1.  **Development Evaluation:** Run continuously on the synthetic fixture (`O1`) during CI/CD.
2.  **Final Evaluation:** Run strictly on the hold-out test set of the PhysioNet dataset. The test set must NOT be viewed or used during development.

## Reporting Format
The evaluation harness outputs a JSON report containing aggregate metrics and pass/fail status for each KPI. This report is required for release approval.
