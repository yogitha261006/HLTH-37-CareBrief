import os
import time
import math
import re
from typing import Any, Dict, List, Optional, Tuple

from .base import BaseModel, GenerationResult

class ExtractiveModel(BaseModel):
    """
    Extractive summarization model using TextRank + Clinical Relevance.
    """
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        super().__init__(config)
        self.max_sentences = self.config.get('max_sentences', 5)
        self.min_sentences = self.config.get('min_sentences', 1)
        self.relevance_threshold = self.config.get('relevance_threshold', 0.5)
        
        self.model = None
        self._clinical_terms = {"diagnosis", "diagnosed", "medication", "prescribed", "procedure", "surgery", "treatment", "symptom"}
        
        if not self.is_mock:
            self._initialize_model()
            
    def _initialize_model(self):
        try:
            from sentence_transformers import SentenceTransformer
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
            self.use_tf_idf = False
        except ImportError:
            self.use_tf_idf = True
            try:
                from sklearn.feature_extraction.text import TfidfVectorizer
                self.vectorizer = TfidfVectorizer(stop_words='english')
            except ImportError:
                # Fallback to very basic overlapping if no sklearn
                pass

    def _split_sentences(self, text: str) -> List[str]:
        # Basic sentence splitting
        sentences = re.split(r'(?<=[.!?])\s+', text)
        return [s.strip() for s in sentences if s.strip()]

    def _score_clinical_relevance(self, sentence: str) -> float:
        words = set(re.findall(r'\w+', sentence.lower()))
        overlap = len(words.intersection(self._clinical_terms))
        return min(1.0, overlap * 0.2)
        
    def _calculate_similarity(self, sentences: List[str]) -> List[List[float]]:
        n = len(sentences)
        sim_matrix = [[0.0]*n for _ in range(n)]
        
        if self.is_mock:
            # Mock similarity
            for i in range(n):
                for j in range(n):
                    if i != j:
                        sim_matrix[i][j] = 0.5
            return sim_matrix

        if not self.use_tf_idf and self.model is not None:
            from sentence_transformers.util import cos_sim
            embeddings = self.model.encode(sentences)
            sim = cos_sim(embeddings, embeddings).numpy()
            return sim.tolist()
        elif hasattr(self, 'vectorizer'):
            from sklearn.metrics.pairwise import cosine_similarity
            tfidf = self.vectorizer.fit_transform(sentences)
            sim = cosine_similarity(tfidf, tfidf)
            return sim.tolist()
        else:
            # Fallback trivial sim
            for i in range(n):
                for j in range(n):
                    if i != j:
                        words_i = set(sentences[i].lower().split())
                        words_j = set(sentences[j].lower().split())
                        if not words_i or not words_j:
                            continue
                        overlap = len(words_i.intersection(words_j))
                        sim_matrix[i][j] = overlap / (math.log(len(words_i)) + math.log(len(words_j)) + 1e-5)
            return sim_matrix

    def _textrank(self, sentences: List[str], sim_matrix: List[List[float]], d: float = 0.85, max_iter: int = 50) -> List[float]:
        n = len(sentences)
        scores = [1.0]*n
        
        for _ in range(max_iter):
            new_scores = [1.0 - d]*n
            for i in range(n):
                for j in range(n):
                    if i != j:
                        # sum of weights of edges from j
                        sum_w = sum(sim_matrix[j][k] for k in range(n) if k != j)
                        if sum_w > 0:
                            new_scores[i] += d * sim_matrix[i][j] * scores[j] / sum_w
            scores = new_scores
        return scores

    def generate(self, input_text: str, evidence: Any = None, **kwargs) -> GenerationResult:
        start_time = time.time()
        
        sentences = self._split_sentences(input_text)
        if not sentences:
            return GenerationResult(
                text="",
                metadata=self.get_model_info(),
                latency_ms=(time.time() - start_time) * 1000
            )

        if self.is_mock:
            num_to_pick = min(len(sentences), self.max_sentences)
            selected = sentences[:num_to_pick]
            return GenerationResult(
                text=" ".join(selected),
                metadata=self.get_model_info(),
                evidence_ids=["mock_evidence_1"],
                confidence=0.9,
                latency_ms=(time.time() - start_time) * 1000
            )

        # 1. Similarity Matrix
        sim_matrix = self._calculate_similarity(sentences)
        
        # 2. TextRank scores
        tr_scores = self._textrank(sentences, sim_matrix)
        
        # 3. Clinical relevance
        final_scores = []
        for i, s in enumerate(sentences):
            clin_score = self._score_clinical_relevance(s)
            # Combine TextRank and clinical relevance
            score = (tr_scores[i] * 0.6) + (clin_score * 0.4)
            final_scores.append((score, i, s))
            
        # 4. Sort and select
        final_scores.sort(reverse=True)
        selected_count = max(self.min_sentences, min(self.max_sentences, len(sentences)))
        
        # Keep original order for the summary
        selected_sentences = sorted(final_scores[:selected_count], key=lambda x: x[1])
        summary_text = " ".join([s for _, _, s in selected_sentences])
        
        latency = (time.time() - start_time) * 1000
        
        return GenerationResult(
            text=summary_text,
            metadata=self.get_model_info(),
            evidence_ids=["extractive_evidence"], # simplistic mapping
            confidence=final_scores[0][0] if final_scores else 1.0,
            latency_ms=latency
        )

    def get_model_info(self) -> Dict[str, str]:
        return {
            "name": "ExtractiveSummarizer-TextRank",
            "version": "1.0",
            "type": "extractive",
            "is_mock": str(self.is_mock)
        }
