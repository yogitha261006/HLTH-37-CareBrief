import os
import json
import numpy as np
from typing import List, Dict, Any

class CalibrationEvaluator:
    """Calibration evaluation for models."""
    def __init__(self, metrics_dir: str = "artifacts/metrics/"):
        self.metrics_dir = metrics_dir
        if not os.path.exists(self.metrics_dir):
            os.makedirs(self.metrics_dir, exist_ok=True)
            
    def compute_ece(self, confidences: List[float], accuracies: List[bool], n_bins: int = 10) -> float:
        if not confidences or not accuracies or len(confidences) != len(accuracies):
            return 0.0
            
        bin_boundaries = np.linspace(0, 1, n_bins + 1)
        ece = 0.0
        n_samples = len(confidences)
        
        for i in range(n_bins):
            bin_lower = bin_boundaries[i]
            bin_upper = bin_boundaries[i+1]
            
            in_bin = [(conf, acc) for conf, acc in zip(confidences, accuracies) 
                      if bin_lower <= conf < bin_upper or (i == n_bins - 1 and conf == bin_upper)]
                      
            if not in_bin:
                continue
                
            bin_confs, bin_accs = zip(*in_bin)
            bin_acc_mean = np.mean(bin_accs)
            bin_conf_mean = np.mean(bin_confs)
            
            bin_weight = len(in_bin) / n_samples
            ece += bin_weight * np.abs(bin_acc_mean - bin_conf_mean)
            
        return float(ece)
        
    def compute_reliability_diagram(self, confidences: List[float], accuracies: List[bool], n_bins: int = 10) -> Dict[str, List[float]]:
        bin_boundaries = np.linspace(0, 1, n_bins + 1)
        bin_accs = []
        bin_confs = []
        bin_counts = []
        
        for i in range(n_bins):
            bin_lower = bin_boundaries[i]
            bin_upper = bin_boundaries[i+1]
            
            in_bin = [(conf, acc) for conf, acc in zip(confidences, accuracies) 
                      if bin_lower <= conf < bin_upper or (i == n_bins - 1 and conf == bin_upper)]
                      
            if not in_bin:
                bin_accs.append(0.0)
                bin_confs.append(0.0)
                bin_counts.append(0)
                continue
                
            b_c, b_a = zip(*in_bin)
            bin_accs.append(float(np.mean(b_a)))
            bin_confs.append(float(np.mean(b_c)))
            bin_counts.append(len(in_bin))
            
        return {
            "bin_edges": [float(b) for b in bin_boundaries],
            "bin_accs": bin_accs,
            "bin_confs": bin_confs,
            "bin_counts": bin_counts
        }
        
    def compute_confidence_distribution(self, confidences: List[float]) -> Dict[str, Any]:
        hist, bin_edges = np.histogram(confidences, bins=10, range=(0, 1))
        return {
            "counts": [int(h) for h in hist],
            "bin_edges": [float(b) for b in bin_edges]
        }
        
    def evaluate_and_save(self, confidences: List[float], accuracies: List[bool], run_id: str, n_bins: int = 10):
        ece = self.compute_ece(confidences, accuracies, n_bins)
        rel_diag = self.compute_reliability_diagram(confidences, accuracies, n_bins)
        conf_dist = self.compute_confidence_distribution(confidences)
        
        results = {
            "ece": ece,
            "reliability_diagram": rel_diag,
            "confidence_distribution": conf_dist
        }
        
        output_path = os.path.join(self.metrics_dir, f"calibration_{run_id}.json")
        with open(output_path, 'w') as f:
            json.dump(results, f, indent=2)
            
        return results
