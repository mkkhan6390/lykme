import cv2
import numpy as np


class BrightnessAnalyzer:
    def score(self, image: np.ndarray) -> float:
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        return float(hsv[:, :, 2].mean())

    def is_acceptable(
        self,
        score: float,
        minimum: float = 60.0,
        maximum: float = 220.0,
    ) -> bool:
        return minimum <= score <= maximum