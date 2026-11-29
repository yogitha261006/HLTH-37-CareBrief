import re
from dataclasses import dataclass
from typing import Dict, List, Any

try:
    import textstat
    TEXTSTAT_AVAILABLE = True
except ImportError:
    TEXTSTAT_AVAILABLE = False


@dataclass
class ReadabilityReport:
    flesch_reading_ease: float
    flesch_kincaid_grade: float
    avg_sentence_length: float
    avg_word_length: float
    avg_syllables_per_word: float
    complex_word_count: int
    total_words: int
    total_sentences: int
    medical_jargon_density: float


class ReadabilityAnalyzer:
    """Analyzes readability of patient instructions."""

    def __init__(self):
        pass

    def count_syllables(self, word: str) -> int:
        """Count syllables in a word."""
        word = word.lower()
        if len(word) <= 3:
            return 1
        word = re.sub(r'(?:[^laeiouy]es|ed|[^laeiouy]e)$', '', word)
        word = re.sub(r'^y', '', word)
        syllables = len(re.findall(r'[aeiouy]{1,2}', word))
        return max(1, syllables)

    def analyze(self, text: str) -> ReadabilityReport:
        """Analyze text and generate a readability report."""
        if not text or not text.strip():
            return ReadabilityReport(0.0, 0.0, 0.0, 0.0, 0.0, 0, 0, 0, 0.0)

        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        
        words = re.findall(r'\b\w+\b', text)
        
        total_sentences = len(sentences) or 1
        total_words = len(words) or 1
        
        avg_sentence_length = total_words / total_sentences
        
        total_chars = sum(len(word) for word in words)
        avg_word_length = total_chars / total_words
        
        total_syllables = sum(self.count_syllables(word) for word in words)
        avg_syllables_per_word = total_syllables / total_words
        
        complex_words = [word for word in words if self.count_syllables(word) >= 3]
        complex_word_count = len(complex_words)
        
        if TEXTSTAT_AVAILABLE:
            flesch_reading_ease = textstat.flesch_reading_ease(text)
            flesch_kincaid_grade = textstat.flesch_kincaid_grade(text)
        else:
            # Fallback formulas
            flesch_reading_ease = 206.835 - 1.015 * avg_sentence_length - 84.6 * avg_syllables_per_word
            flesch_kincaid_grade = 0.39 * avg_sentence_length + 11.8 * avg_syllables_per_word - 15.59

        return ReadabilityReport(
            flesch_reading_ease=flesch_reading_ease,
            flesch_kincaid_grade=flesch_kincaid_grade,
            avg_sentence_length=avg_sentence_length,
            avg_word_length=avg_word_length,
            avg_syllables_per_word=avg_syllables_per_word,
            complex_word_count=complex_word_count,
            total_words=total_words,
            total_sentences=total_sentences,
            medical_jargon_density=0.0  # Will be populated later or externally
        )
