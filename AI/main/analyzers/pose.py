import numpy as np


class PoseAnalyzer:
    """Evaluate face pose when the detector exposes pose values."""

    def score(self, pose: np.ndarray | None) -> float:
        if pose is None:
            return 1.0

        yaw, pitch, roll = np.abs(pose.astype(float)[:3])
        max_angle = max(yaw, pitch, roll)
        return max(0.0, 1.0 - (max_angle / 45.0))

    def is_acceptable(self, pose: np.ndarray | None, maximum_angle: float = 35.0) -> bool:
        if pose is None:
            return True
        return bool(np.max(np.abs(pose.astype(float)[:3])) <= maximum_angle)
