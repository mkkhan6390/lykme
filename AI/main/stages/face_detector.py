from main.models.model_manager import get_model_manager
from main.pipeline.base import PipelineStage
from main.pipeline.context import PipelineContext


class FaceDetectionStage(PipelineStage):
    def __init__(self):
        self.models = get_model_manager()

    def process(self, context: PipelineContext) -> PipelineContext:
        if context.image is None:
            return context.reject("INVALID_IMAGE", "No decoded image is available.")

        faces, det_size = self.models.detect_faces(context.image)

        context.data["faces"] = faces
        context.data["face_count"] = len(faces)
        context.data["detection_size"] = det_size

        return context
