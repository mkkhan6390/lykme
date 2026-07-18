from functools import lru_cache

import numpy as np

from main.core.config import settings


class ModelManager:
    def __init__(self):
        from insightface.app import FaceAnalysis

        self.face_app = FaceAnalysis(name=settings.FACE_MODEL_PACK)
        self.current_det_size: tuple[int, int] | None = None

        self.prepare(settings.FACE_DETECTION_SIZE_LIST[0])

    def prepare(self, det_size: tuple[int, int]) -> None:
        """Prepare InsightFace for a detector input size."""
        if self.current_det_size == det_size:
            return

        self.face_app.prepare(ctx_id=-1, det_size=det_size)
        self.current_det_size = det_size

    def detect_faces(self, image: np.ndarray) -> tuple[list, tuple[int, int]]:
        """Detect faces, retrying with larger detector sizes when needed."""
        last_faces = []
        last_size = settings.FACE_DETECTION_SIZE_LIST[0]

        for det_size in settings.FACE_DETECTION_SIZE_LIST:
            self.prepare(det_size)
            faces = self.face_app.get(image)
            last_faces = faces
            last_size = det_size

            if faces:
                return faces, det_size

        return last_faces, last_size


@lru_cache
def get_model_manager() -> ModelManager:
    return ModelManager()
