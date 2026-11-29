import json
import csv
import os
from typing import List, Dict, Any

class ReportGenerator:
    """Generates evaluation reports in multiple formats."""

    @staticmethod
    def generate_json(results: Dict[str, Any], output_path: str):
        """Save results to JSON format."""
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w") as f:
            json.dump(results, f, indent=2)

    @staticmethod
    def generate_csv(results: Dict[str, Any], output_path: str):
        """Save summary metrics to CSV."""
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        metrics = results.get("metrics", {})
        if not metrics:
            return
            
        with open(output_path, "w", newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["Metric", "Mean", "Median", "P50", "P95", "P99", "Std", "CI_Lower", "CI_Upper"])
            
            for metric_name, stats in metrics.items():
                if isinstance(stats, dict):
                    writer.writerow([
                        metric_name, 
                        f"{stats.get('mean', 0):.4f}", 
                        f"{stats.get('median', 0):.4f}", 
                        f"{stats.get('p50', 0):.4f}", 
                        f"{stats.get('p95', 0):.4f}", 
                        f"{stats.get('p99', 0):.4f}", 
                        f"{stats.get('std', 0):.4f}",
                        f"{stats.get('CI', [0,0])[0]:.4f}",
                        f"{stats.get('CI', [0,0])[1]:.4f}"
                    ])

    @staticmethod
    def generate_markdown(results: Dict[str, Any], output_path: str):
        """Save human-readable report."""
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        lines = ["# O3 Patient Instruction System Evaluation Report", ""]
        
        kpi_report = results.get("kpi_report", {})
        if kpi_report:
            lines.append("## KPI Results")
            for kpi_id, kpi_data in kpi_report.items():
                status = "✅ PASSED" if kpi_data.get('passed') else "❌ FAILED"
                lines.append(f"**{kpi_id}**: {status}")
                lines.append(f"- Actual: {kpi_data.get('actual')}")
                lines.append(f"- Target: {kpi_data.get('target')}")
                lines.append(f"- Details: {kpi_data.get('explanation')}")
                lines.append("")
                
        metrics = results.get("metrics", {})
        if metrics:
            lines.append("## Summary Statistics")
            lines.append("| Metric | Mean | P95 |")
            lines.append("|---|---|---|")
            for m_name, m_stats in metrics.items():
                if isinstance(m_stats, dict):
                    lines.append(f"| {m_name} | {m_stats.get('mean',0):.4f} | {m_stats.get('p95',0):.4f} |")
                    
        with open(output_path, "w") as f:
            f.write("\n".join(lines))
