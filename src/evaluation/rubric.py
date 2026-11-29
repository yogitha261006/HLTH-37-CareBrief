import re
from dataclasses import dataclass
from typing import Dict, Any
from src.o3_patient.readability import ReadabilityReport
from src.o3_patient.jargon import JargonReport

@dataclass
class RubricScore:
    total_score: float
    criteria_scores: Dict[str, float]
    version: str
    explanation: str

class ReadabilityRubric:
    """Frozen readability rubric evaluator."""
    VERSION = '1.0.0'

    def __init__(self, weights: Dict[str, float] = None):
        self.weights = weights or {
            'sentence_simplicity': 0.20,
            'vocabulary_accessibility': 0.20,
            'medical_jargon_handling': 0.30,
            'instruction_clarity': 0.15,
            'actionability': 0.15
        }

    def score(self, text: str, readability_report: ReadabilityReport, jargon_report: JargonReport) -> RubricScore:
        scores = {}
        explanations = []

        # 1. sentence_simplicity
        sl = readability_report.avg_sentence_length
        if sl <= 10:
            scores['sentence_simplicity'] = 100.0
        elif sl >= 25:
            scores['sentence_simplicity'] = 0.0
        else:
            scores['sentence_simplicity'] = 100.0 - ((sl - 10) / 15) * 100.0

        # 2. vocabulary_accessibility
        syl = readability_report.avg_syllables_per_word
        if syl <= 1.2:
            scores['vocabulary_accessibility'] = 100.0
        elif syl >= 2.0:
            scores['vocabulary_accessibility'] = 0.0
        else:
            scores['vocabulary_accessibility'] = 100.0 - ((syl - 1.2) / 0.8) * 100.0

        # 3. medical_jargon_handling
        # Check unexplained jargon (those not in parens)
        # Assuming the pipeline replaces jargon, if jargon_density is still high, it's bad.
        density = jargon_report.jargon_density
        if density <= 0.01:
            scores['medical_jargon_handling'] = 100.0
        elif density >= 0.05:
            scores['medical_jargon_handling'] = 0.0
        else:
            scores['medical_jargon_handling'] = 100.0 - ((density - 0.01) / 0.04) * 100.0

        # 4. instruction_clarity
        # Check for bullet points or action verbs
        has_bullets = bool(re.search(r'^\s*[-*•]\s', text, re.MULTILINE))
        scores['instruction_clarity'] = 100.0 if has_bullets else 50.0

        # 5. actionability
        # Check for time/quantities
        has_quantities = bool(re.search(r'\b\d+\b', text))
        has_time = bool(re.search(r'\b(hours|days|weeks|morning|night)\b', text, re.IGNORECASE))
        if has_quantities and has_time:
            scores['actionability'] = 100.0
        elif has_quantities or has_time:
            scores['actionability'] = 75.0
        else:
            scores['actionability'] = 40.0

        total_score = sum(scores[c] * self.weights[c] for c in self.weights)

        for c, s in scores.items():
            explanations.append(f"{c}: {s:.1f}")

        return RubricScore(
            total_score=total_score,
            criteria_scores=scores,
            version=self.VERSION,
            explanation="; ".join(explanations)
        )
