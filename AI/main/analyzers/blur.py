import cv2
import numpy as np


class BlurAnalyzer:
    def score(self, image: np.ndarray) -> float:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        return float(cv2.Laplacian(gray, cv2.CV_64F).var())

    def is_acceptable(self, score: float, threshold: float = 100.0) -> bool:
        return score >= threshold