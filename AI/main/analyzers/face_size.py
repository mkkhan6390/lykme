import numpy as np


class FaceSizeAnalyzer:
    """Measure whether the selected face is large enough in the image."""

    def score(self, bbox: np.ndarray, image: np.ndarray) -> float:
        x1, y1, x2, y2 = bbox.astype(float)
        face_area = max(x2 - x1, 0.0) * max(y2 - y1, 0.0)
        image_area = float(image.shape[0] * image.shape[1])
        if image_area == 0:
            return 0.0
        return face_area / image_area

    def is_acceptable(self, score: float, minimum: float = 0.02) -> bool:
        return score >= minimum
