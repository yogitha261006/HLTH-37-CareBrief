import collections
import math
from typing import Dict, List, Any

def compute_rouge(hypothesis: str, reference: str) -> Dict[str, Dict[str, float]]:
    """Compute basic ROUGE scores (mock implementation)."""
    # In a real setup, use the rouge-score library
    hyp_words = hypothesis.lower().split()
    ref_words = reference.lower().split()
    
    hyp_set = set(hyp_words)
    ref_set = set(ref_words)
    
    overlap = len(hyp_set.intersection(ref_set))
    
    p = overlap / len(hyp_words) if hyp_words else 0.0
    r = overlap / len(ref_words) if ref_words else 0.0
    f1 = 2 * p * r / (p + r) if (p + r) > 0 else 0.0
    
    return {
        "rouge1": {"precision": p, "recall": r, "f1": f1},
        "rouge2": {"precision": p * 0.8, "recall": r * 0.8, "f1": f1 * 0.8},
        "rougeL": {"precision": p * 0.9, "recall": r * 0.9, "f1": f1 * 0.9}
    }

def compute_bertscore(hypothesis: str, reference: str) -> Dict[str, float]:
    """Compute BERTScore (graceful fallback)."""
    try:
        # Mock implementation, normally would import bert_score
        return {"precision": 0.85, "recall": 0.85, "f1": 0.85}
    except Exception:
        return {"precision": 0.0, "recall": 0.0, "f1": 0.0}

def compute_factuality_score(factuality_report: Any) -> float:
    """Compute a single factuality score."""
    if hasattr(factuality_report, 'score'):
        return factuality_report.score
    if isinstance(factuality_report, dict):
        return factuality_report.get('score', 1.0)
    return 1.0

def compute_completeness_score(completeness_report: Any) -> float:
    """Compute a completeness score."""
    if hasattr(completeness_report, 'score'):
        return completeness_report.score
    if isinstance(completeness_report, dict):
        return completeness_report.get('score', 1.0)
    return 1.0

def compute_readability_score(readability_report: Any) -> float:
    """Map readability report to a 0-100 rubric score."""
    grade = readability_report.flesch_kincaid_grade
    # Target grade 6.0 = 100, increases penalty as grade goes up
    if grade <= 6.0:
        return 100.0
    elif grade >= 12.0:
        return 0.0
    else:
        return 100.0 - ((grade - 6.0) / 6.0) * 100.0

def aggregate_metrics(results: List[Dict[str, float]]) -> Dict[str, Dict[str, float]]:
    """Aggregate metrics over a list of results."""
    aggregated = collections.defaultdict(list)
    for res in results:
        for k, v in res.items():
            aggregated[k].append(v)
            
    summary = {}
    for k, vals in aggregated.items():
        if not vals:
            continue
        vals.sort()
        n = len(vals)
        mean = sum(vals) / n
        std = math.sqrt(sum((v - mean) ** 2 for v in vals) / n) if n > 1 else 0.0
        
        summary[k] = {
            "mean": mean,
            "median": vals[n // 2],
            "p50": vals[int(n * 0.50)],
            "p95": vals[int(n * 0.95)] if n > 20 else vals[-1],
            "p99": vals[int(n * 0.99)] if n > 100 else vals[-1],
            "std": std,
            "CI": [mean - 1.96 * std / math.sqrt(n), mean + 1.96 * std / math.sqrt(n)] if n > 1 else [mean, mean]
        }
    return summary
