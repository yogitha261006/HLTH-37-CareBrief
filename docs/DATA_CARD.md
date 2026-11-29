# Data Card: HLTH-37 Capstone Data

## Source Dataset
*   **Name:** PhysioNet Discharge Me! v1.3
*   **Description:** A large-scale dataset of clinical discharge summaries designed for evaluating summarization and simplification tasks.
*   **Source:** [PhysioNet](https://physionet.org/)
*   **Access Requirements:** Credentialed access required. Users must have a PhysioNet account, complete human subjects training (CITI), and sign the data use agreement.

## Schema Description
The core dataset consists of clinical text fields. Primary fields used:
*   `subject_id`: Unique identifier for the patient.
*   `hadm_id`: Hospital admission identifier.
*   `text`: The full, raw clinical discharge note.
*   `hospital_course`: The target human-written hospital course summary (used for evaluation).
*   `discharge_instructions`: The target human-written patient instructions.

## Development Fixture
Due to the credentialed nature of PhysioNet, a **Synthetic Fixture** (`O1`) is provided for development, continuous integration, and demonstration purposes.
*   **Content:** 10 fully synthetic, de-identified patient records.
*   **Format:** JSON / CSV.
*   **Purpose:** Allows the system to run and be tested without requiring actual PHI or PhysioNet credentials.

## Preprocessing Steps
1.  **Anonymization:** Real data from PhysioNet is already de-identified. Synthetic data never contained PHI.
2.  **Cleaning:** Removal of extraneous whitespace, standardized section headers, and filtering of extremely short or empty documents.
3.  **Tokenization:** Handled dynamically by the respective HuggingFace tokenizers or spaCy models.

## Leakage Controls
*   **Subject-Level Splitting:** Data is strictly split into train/val/test sets based on `subject_id` to ensure no patient overlaps across splits. This prevents the model from memorizing patient-specific patterns.

## Limitations
*   The synthetic fixture does not capture the full complexity and variability of real clinical notes.
*   The PhysioNet data is derived from a specific ICU population (MIMIC-IV) and may not generalize perfectly to outpatient settings or other hospital systems.
*   The data contains inherent biases reflecting the demographics and practices of the source institution.
