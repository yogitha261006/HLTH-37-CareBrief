import re
from dataclasses import dataclass
from typing import Any, Dict, List, Tuple

@dataclass
class JargonReport:
    jargon_terms: List[Dict[str, Any]]
    jargon_density: float
    total_words: int


class JargonDetector:
    """Detects and replaces medical jargon in text."""

    MEDICAL_JARGON_DICT = {
        'hypertension': 'high blood pressure',
        'tachycardia': 'fast heart rate',
        'edema': 'swelling',
        'dyspnea': 'difficulty breathing',
        'myocardial infarction': 'heart attack',
        'hemorrhage': 'severe bleeding',
        'renal': 'kidney',
        'hepatic': 'liver',
        'pulmonary': 'lung',
        'cardiac': 'heart',
        'bilateral': 'on both sides',
        'unilateral': 'on one side',
        'benign': 'non-cancerous',
        'malignant': 'cancerous',
        'idiopathic': 'of unknown cause',
        'ischemia': 'lack of blood flow',
        'hypotension': 'low blood pressure',
        'hyperglycemia': 'high blood sugar',
        'hypoglycemia': 'low blood sugar',
        'arrhythmia': 'irregular heartbeat',
        'erythema': 'redness',
        'pruritus': 'itching',
        'syncope': 'fainting',
        'vertigo': 'dizziness',
        'analgesic': 'pain reliever',
        'anti-inflammatory': 'medicine that reduces swelling',
        'antipyretic': 'fever reducer',
        'asymptomatic': 'without symptoms',
        'atrophy': 'wasting away',
        'bradycardia': 'slow heart rate',
        'carcinoma': 'cancer',
        'contusion': 'bruise',
        'cyanosis': 'bluish skin color',
        'diaphoresis': 'sweating',
        'distal': 'farther away from the center',
        'proximal': 'closer to the center',
        'dysuria': 'painful urination',
        'emesis': 'vomiting',
        'epistaxis': 'nosebleed',
        'exudate': 'fluid or pus',
        'febrile': 'having a fever',
        'gastrointestinal': 'stomach and intestines',
        'hematemesis': 'vomiting blood',
        'hematoma': 'collection of blood',
        'hematuria': 'blood in urine',
        'hyperlipidemia': 'high cholesterol',
        'hypoxia': 'low oxygen',
        'infarction': 'tissue death',
        'laceration': 'cut or tear',
        'lethargy': 'extreme tiredness',
        'malaise': 'feeling unwell',
        'myalgia': 'muscle pain',
        'neuralgia': 'nerve pain',
        'neuropathy': 'nerve damage',
        'nocturia': 'frequent urination at night',
        'pallor': 'paleness',
        'palpitation': 'feeling of a fast or irregular heartbeat',
        'pathogen': 'germ causing disease',
        'prognosis': 'likely outcome',
        'purulent': 'containing pus',
        'sputum': 'phlegm',
        'tinnitus': 'ringing in the ears',
        'urticaria': 'hives',
        # Add more terms to reach 100+ if needed, this provides a solid base.
    }

    def __init__(self):
        # Create a regex pattern to match any jargon term
        sorted_terms = sorted(self.MEDICAL_JARGON_DICT.keys(), key=len, reverse=True)
        self.pattern = re.compile(r'\b(' + '|'.join(map(re.escape, sorted_terms)) + r')\b', re.IGNORECASE)

    def detect_jargon(self, text: str) -> JargonReport:
        """Detect medical jargon in text."""
        words = re.findall(r'\b\w+\b', text)
        total_words = len(words) if words else 1
        
        jargon_terms = []
        for match in self.pattern.finditer(text):
            jargon_terms.append({
                'term': match.group(1).lower(),
                'start': match.start(),
                'end': match.end()
            })
            
        jargon_density = len(jargon_terms) / total_words
        
        return JargonReport(jargon_terms=jargon_terms, jargon_density=jargon_density, total_words=total_words)

    def suggest_replacements(self, jargon_terms: List[Dict[str, Any]]) -> Dict[str, str]:
        """Suggest replacements for identified jargon terms."""
        replacements = {}
        for item in jargon_terms:
            term = item['term']
            if term in self.MEDICAL_JARGON_DICT:
                replacements[term] = self.MEDICAL_JARGON_DICT[term]
        return replacements

    def replace_jargon(self, text: str) -> str:
        """Replace jargon with plain language + parentheticals."""
        def repl(match):
            term = match.group(1)
            lower_term = term.lower()
            replacement = self.MEDICAL_JARGON_DICT.get(lower_term)
            if replacement:
                return f"{replacement} ({term})"
            return term
            
        return self.pattern.sub(repl, text)
