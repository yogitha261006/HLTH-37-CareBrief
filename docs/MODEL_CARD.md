# Model Card: HLTH-37 NLP Models

## 1. distilBART (Generative Summarization)
*   **Model ID:** `sshleifer/distilbart-cnn-12-6`
*   **Type:** Sequence-to-Sequence (Seq2Seq) Transformer.
*   **Intended Use:** Abstractive summarization of the hospital course (O2).
*   **Limitations:** May hallucinate facts not present in the source text. Limited context window (typically 1024 tokens), requiring truncation for long clinical notes.

## 2. TextRank (Extractive Summarization)
*   **Implementation:** Custom implementation utilizing `spaCy` for sentence segmentation and TF-IDF / PageRank for sentence scoring.
*   **Type:** Unsupervised graph-based ranking algorithm.
*   **Intended Use:** Extractive summarization to provide a highly factual, verbatim baseline (O2).
*   **Limitations:** Summaries can lack flow and cohesion. Cannot simplify terminology.

## 3. DeBERTa-v3 NLI (Safety Verification)
*   **Model ID:** `cross-encoder/nli-deberta-v3-small`
*   **Type:** Cross-Encoder for Natural Language Inference.
*   **Intended Use:** Determining if the generated summary/instructions are entailed by the original clinical note (Verification Gate).
*   **Limitations:** Sensitive to phrasing. May struggle with complex implicit medical reasoning.

## 4. all-MiniLM-L6-v2 (Embeddings)
*   **Model ID:** `sentence-transformers/all-MiniLM-L6-v2`
*   **Type:** Sentence embedding model.
*   **Intended Use:** Semantic similarity checks and jargon contextualization.

## 5. spaCy (NLP Pipeline)
*   **Model ID:** `en_core_web_sm`
*   **Type:** General-purpose NLP pipeline.
*   **Intended Use:** Tokenization, sentence boundary detection, Part-of-Speech tagging, and basic Named Entity Recognition.

## Ethical Considerations
*   **Automation Bias:** Users must not blindly trust the model outputs. The Safety Gate is designed to mitigate this, but human oversight is mandatory.
*   **Bias in Training Data:** Models pre-trained on general internet text or specific clinical corpora may exhibit demographic or socioeconomic biases.
*   **Hallucinations:** Generative models can confidently invent medical information. The system architecture enforces an entailment check to catch these.
