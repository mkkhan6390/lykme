import numpy as np


class SimilarityService:

    @staticmethod
    def cosine(
        v1: np.ndarray,
        v2: np.ndarray,
    ) -> float:

        return float(np.dot(v1, v2))