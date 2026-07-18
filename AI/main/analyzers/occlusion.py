import numpy as np


class OcclusionAnalyzer:
    """Basic landmark-presence check used as an occlusion proxy."""

    def score(self, landmarks: np.ndarray | None) -> float:
        if landmarks is None or len(landmarks) == 0:
            return 0.0
        finite = np.isfinite(landmarks).all(axis=1)
        return float(finite.mean())

    def is_acceptable(self, score: float, minimum: float = 1.0) -> bool:
        return score >= minimum
