from main.pipeline.base import PipelineStage
from main.pipeline.context import PipelineContext


class FaceSelectionStage(PipelineStage):
    def process(self, context: PipelineContext) -> PipelineContext:
        faces = context.data.get("faces", [])

        if len(faces) == 0:
            return context.reject("NO_FACE_FOUND", "No face was found in the image.")

        if len(faces) > 1:
            return context.reject(
                "MULTIPLE_FACES",
                "Exactly one face must be visible in the image.",
            )

        face = faces[0]

        context.selected_face = face
        context.data["face"] = face
        context.data["confidence"] = round(float(face.det_score), 3)

        return context
