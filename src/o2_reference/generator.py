from typing import Any, Dict, List, Optional, Tuple, Union

from .config import O2Config
from .schema import O2Result
from .baseline_a import ExtractivePipeline
from .baseline_b import GenerativePipeline

class O2Generator:
    """
    Unified O2 generator that can run either baseline_a, baseline_b, or both.
    """
    def __init__(self, config: O2Config):
        self.config = config
        self.pipeline_a = None
        self.pipeline_b = None

    def _get_pipeline_a(self) -> ExtractivePipeline:
        if self.pipeline_a is None:
            self.pipeline_a = ExtractivePipeline(self.config)
        return self.pipeline_a

    def _get_pipeline_b(self) -> GenerativePipeline:
        if self.pipeline_b is None:
            self.pipeline_b = GenerativePipeline(self.config)
        return self.pipeline_b

    def generate(self, record: Dict[str, Any], baseline: str = "b") -> Union[O2Result, Tuple[O2Result, O2Result]]:
        """
        Run the specified baseline(s) on a record.
        
        Args:
            record: The input data record.
            baseline: "a", "b", or "both".
            
        Returns:
            An O2Result (if baseline is "a" or "b") or a tuple of (O2Result_A, O2Result_B).
        """
        baseline = baseline.lower()
        
        if baseline == "a":
            return self._get_pipeline_a().run(record)
        elif baseline == "b":
            return self._get_pipeline_b().run(record)
        elif baseline == "both":
            res_a = self._get_pipeline_a().run(record)
            res_b = self._get_pipeline_b().run(record)
            self._compare_results(res_a, res_b)
            return (res_a, res_b)
        else:
            raise ValueError(f"Invalid baseline: {baseline}. Must be 'a', 'b', or 'both'.")

    def _compare_results(self, res_a: O2Result, res_b: O2Result) -> Dict[str, Any]:
        """
        Compare results from both baselines.
        """
        return {
            "record_id": res_a.record_id,
            "len_a": len(res_a.summary),
            "len_b": len(res_b.summary),
            "latency_diff": res_b.latency_ms - res_a.latency_ms
        }
