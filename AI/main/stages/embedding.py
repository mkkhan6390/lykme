import numpy as np

from main.pipeline.base import PipelineStage
from main.pipeline.context import PipelineContext
from main.utils.vector import normalize


class EmbeddingStage(PipelineStage):
    """Extract and normalize the selected face embedding."""

    embedding_version = "insightface-buffalo_l-v1"

    def process(self, context: PipelineContext) -> PipelineContext:
        if context.selected_face is None:
            return context.reject("MODEL_ERROR", "No selected face is available.")

        raw_embedding = getattr(context.selected_face, "normed_embedding", None)
        if raw_embedding is None:
            raw_embedding = getattr(context.selected_face, "embedding", None)

        if raw_embedding is None:
            return context.reject("MODEL_ERROR", "The face model did not return an embedding.")

        embedding = normalize(np.asarray(raw_embedding, dtype=np.float32))

        context.embedding = embedding
        context.data["embedding"] = embedding.tolist()
        context.data["embedding_dimension"] = int(embedding.shape[0])
        context.data["embedding_version"] = self.embedding_version

        return context
