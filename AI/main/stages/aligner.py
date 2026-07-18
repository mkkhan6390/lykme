import numpy as np

from main.pipeline.base import PipelineStage
from main.pipeline.context import PipelineContext


class AlignmentStage(PipelineStage):
    """Crop the selected face region for downstream model operations."""

    def process(self, context: PipelineContext) -> PipelineContext:
        if context.image is None or context.selected_face is None:
            return context.reject("INVALID_IMAGE", "Face alignment cannot be performed.")

        x1, y1, x2, y2 = context.selected_face.bbox.astype(int)
        height, width = context.image.shape[:2]

        x1 = int(np.clip(x1, 0, width - 1))
        x2 = int(np.clip(x2, 0, width))
        y1 = int(np.clip(y1, 0, height - 1))
        y2 = int(np.clip(y2, 0, height))

        if x2 <= x1 or y2 <= y1:
            return context.reject("LOW_QUALITY", "The detected face bounds are invalid.")

        context.aligned_face = context.image[y1:y2, x1:x2]
        context.data["landmarks"] = getattr(context.selected_face, "kps", None)

        return context
