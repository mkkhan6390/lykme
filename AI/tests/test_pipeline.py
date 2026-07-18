from main.pipeline.base import PipelineStage
from main.pipeline.context import PipelineContext
from main.pipeline.pipeline import Pipeline


class AcceptingStage(PipelineStage):
    def process(self, context: PipelineContext) -> PipelineContext:
        context.data["accepted_stage_ran"] = True
        return context


class RejectingStage(PipelineStage):
    def process(self, context: PipelineContext) -> PipelineContext:
        return context.reject("INVALID_IMAGE", "Rejected during test.")


def test_pipeline_stops_after_rejection() -> None:
    pipeline = Pipeline()
    pipeline.add_stage(RejectingStage())
    pipeline.add_stage(AcceptingStage())

    context = PipelineContext(upload_file=None)  # type: ignore[arg-type]
    result = pipeline.execute(context)

    assert result.accepted is False
    assert result.errors == [
        {"code": "INVALID_IMAGE", "message": "Rejected during test."}
    ]
    assert "accepted_stage_ran" not in result.data
