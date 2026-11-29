# Operations Guide

This document covers running, deploying, and monitoring the HLTH-37 application.

## Running the API Server Locally
The backend is built with FastAPI and runs on Uvicorn.
```bash
cd src
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

## Docker Deployment
The system is packaged as a Docker container for standardized deployment.

1.  **Build the Image:**
    ```bash
    docker build -t hlth37-api .
    ```
2.  **Run the Container:**
    ```bash
    docker run -p 8000:8000 --name hlth37-instance hlth37-api
    ```
*(Note: Initial startup may take a few minutes as HuggingFace models are downloaded to the container's cache.)*

## Configuration
Environment variables are used for configuration. Place them in a `.env` file in the project root.
*   `DATA_MODE`: Set to `fixture` for synthetic data or `physionet` for real data.
*   `LOG_LEVEL`: `INFO`, `DEBUG`, `WARNING`, `ERROR`.
*   `MODEL_CACHE_DIR`: Path to cache HuggingFace models.

## Monitoring and Logging
*   All API requests are logged via Python's standard `logging` module to stdout.
*   **PHI Safety:** The logger is configured to NEVER log the raw `text` input or output summaries to disk to prevent accidental PHI leakage.
*   Monitor the `/health` endpoint for readiness probes in Kubernetes or Docker Swarm.

## Troubleshooting
*   **Issue: Out of Memory (OOM) Errors.**
    *   *Cause:* distilBART or DeBERTa consuming too much RAM.
    *   *Fix:* Increase Docker memory limits, or switch to the `extractive` model fallback.
*   **Issue: Models downloading every startup.**
    *   *Cause:* Docker volume for model cache is not mounted.
    *   *Fix:* Run with `-v /local/path:/root/.cache/huggingface`.
