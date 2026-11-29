import re
from dataclasses import dataclass
from typing import List

from src.o3_patient.readability import ReadabilityAnalyzer, ReadabilityReport

@dataclass
class ControlResult:
    final_text: str
    initial_readability: ReadabilityReport
    final_readability: ReadabilityReport
    iterations_used: int
    changes_made: List[str]
    met_target: bool


class ReadingLevelController:
    """Controls the reading level of patient instructions iteratively."""

    def __init__(self):
        self.analyzer = ReadabilityAnalyzer()

    def _split_long_sentences(self, text: str, max_words: int = 20) -> tuple[str, int]:
        """Splits sentences longer than max_words at conjunctions."""
        sentences = re.split(r'(?<=[.!?]) +', text)
        new_sentences = []
        changes = 0
        
        conjunctions = [r'\band\b', r'\bbut\b', r'\bor\b', r'\bbecause\b']
        pattern = re.compile('(' + '|'.join(conjunctions) + ')', re.IGNORECASE)
        
        for sentence in sentences:
            words = sentence.split()
            if len(words) > max_words:
                # Try to split at a conjunction
                match = pattern.search(sentence)
                if match:
                    part1 = sentence[:match.start()].strip()
                    part2 = sentence[match.end():].strip()
                    
                    if not part1.endswith(('.', '!', '?')):
                        part1 += '.'
                    if part2:
                        part2 = part2[0].upper() + part2[1:]
                    
                    new_sentences.append(f"{part1} {part2}")
                    changes += 1
                else:
                    new_sentences.append(sentence)
            else:
                new_sentences.append(sentence)
                
        return ' '.join(new_sentences), changes

    def _simplify_words(self, text: str) -> tuple[str, int]:
        """Replaces complex words (very basic heuristic)."""
        # In a real system, this would use a complex synonym dictionary.
        # We'll just do a few common examples for demonstration.
        simplifications = {
            'utilize': 'use',
            'facilitate': 'help',
            'administer': 'give',
            'initiate': 'start',
            'terminate': 'stop',
            'subsequently': 'then',
            'experiencing': 'having'
        }
        
        changes = 0
        for complex_word, simple_word in simplifications.items():
            pattern = re.compile(rf'\b{complex_word}\b', re.IGNORECASE)
            if pattern.search(text):
                text = pattern.sub(simple_word, text)
                changes += 1
                
        return text, changes

    def control(self, text: str, target_grade: float = 6.0, max_iterations: int = 3) -> ControlResult:
        """Iteratively adjust text to meet target reading grade."""
        current_text = text
        initial_readability = self.analyzer.analyze(current_text)
        current_readability = initial_readability
        
        iterations = 0
        changes_made = []
        
        while current_readability.flesch_kincaid_grade > target_grade and iterations < max_iterations:
            iterations += 1
            
            # 1. Split long sentences
            current_text, splits = self._split_long_sentences(current_text)
            if splits > 0:
                changes_made.append(f"Iteration {iterations}: Split {splits} long sentences.")
                
            # 2. Simplify words
            current_text, word_changes = self._simplify_words(current_text)
            if word_changes > 0:
                changes_made.append(f"Iteration {iterations}: Simplified {word_changes} complex words.")
                
            current_readability = self.analyzer.analyze(current_text)
            
            if splits == 0 and word_changes == 0:
                break # No more changes can be made with current heuristics
                
        met_target = current_readability.flesch_kincaid_grade <= target_grade
        
        return ControlResult(
            final_text=current_text,
            initial_readability=initial_readability,
            final_readability=current_readability,
            iterations_used=iterations,
            changes_made=changes_made,
            met_target=met_target
        )
