from abc import ABC, abstractmethod

from main.pipeline.context import PipelineContext


class PipelineStage(ABC):

    @abstractmethod
    def process(
        self,
        context: PipelineContext,
    ) -> PipelineContext:
        pass