from main.pipeline.context import PipelineContext
from main.pipeline.base import PipelineStage


class Pipeline:

    def __init__(self):

        self.stages: list[PipelineStage] = []

    def add_stage(
        self,
        stage: PipelineStage,
    ):

        self.stages.append(stage)

    def execute(
        self,
        context: PipelineContext,
    ) -> PipelineContext:

        for stage in self.stages:

            if not context.accepted:
                break

            context = stage.process(context)

        return context