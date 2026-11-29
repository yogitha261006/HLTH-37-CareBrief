# API Documentation

The HLTH-37 system exposes a FastAPI backend for analysis and processing.

## Base URL
`http://localhost:8000/api/v1`

## Endpoints

### 1. GET `/health`
Returns the health status of the API and loaded models.
*   **Response:** `{"status": "healthy", "models_loaded": true}`

### 2. GET `/version`
Returns the current API version.
*   **Response:** `{"version": "1.0.0"}`

### 3. POST `/analyze`
Full pipeline endpoint: Ingests clinical text, generates summary (O2), simplifies (O3), and verifies (Safety Gate).

*   **Request Schema:**
    ```json
    {
      "text": "Pt admitted for acute exacerbation of CHF. Diuresed with IV furosemide...",
      "model_type": "generative", // or "extractive"
      "target_reading_level": 8.0
    }
    ```
*   **Response Schema:**
    ```json
    {
      "original_text": "...",
      "summary": "Patient was admitted for heart failure. Treated with water pills.",
      "safety_decision": "ACCEPT", // ACCEPT, REVIEW, ABSTAIN
      "entailment_score": 0.95,
      "metrics": {
        "flesch_kincaid": 6.5,
        "latency_ms": 1250
      }
    }
    ```

### 4. POST `/generate` (O2 Only)
Generates the hospital course summary without O3 simplification or safety checks.

### 5. POST `/verify` (Safety Gate Only)
Compares a given summary against a source text and returns the entailment score and decision.

### 6. POST `/evaluate` (O5 Harness)
Triggers a run of the automated evaluation harness against the synthetic fixture.

## Error Handling
The API uses standard HTTP status codes:
*   `200 OK`: Request successful.
*   `400 Bad Request`: Invalid input or missing text.
*   `422 Unprocessable Entity`: Validation error (schema mismatch).
*   `500 Internal Server Error`: Model failure or backend crash.

## Example Request
```bash
curl -X POST "http://localhost:8000/api/v1/analyze" \
     -H "Content-Type: application/json" \
     -d '{"text": "Patient has HTN and HLD.", "model_type": "extractive"}'
```
