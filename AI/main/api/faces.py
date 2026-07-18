from fastapi import APIRouter, File, UploadFile

from main.pipeline.context import PipelineContext
from main.pipeline.pipeline import Pipeline
from main.schemas.face import FaceProcessResponse
from main.stages.aligner import AlignmentStage
from main.stages.embedding import EmbeddingStage
from main.stages.face_detector import FaceDetectionStage
from main.stages.face_selection import FaceSelectionStage
from main.stages.image_loader import ImageLoaderStage
from main.stages.image_validator import ImageValidatorStage
from main.stages.quality import QualityStage

router = APIRouter(
    prefix="/faces",
    tags=["Faces"],
)


def build_face_pipeline() -> Pipeline:
    """Create the full face-processing pipeline."""
    pipeline = Pipeline()

    pipeline.add_stage(ImageValidatorStage())
    pipeline.add_stage(ImageLoaderStage())
    pipeline.add_stage(FaceDetectionStage())
    pipeline.add_stage(FaceSelectionStage())
    pipeline.add_stage(QualityStage())
    pipeline.add_stage(AlignmentStage())
    pipeline.add_stage(EmbeddingStage())

    return pipeline


@router.post(
    "/process",
    response_model=FaceProcessResponse,
)
async def process_face(
    image: UploadFile = File(...),
) -> FaceProcessResponse:
    pipeline = build_face_pipeline()

    context = PipelineContext(upload_file=image)

    result = pipeline.execute(context)

    if not result.accepted:
        return FaceProcessResponse(
            accepted=False,
            errors=result.errors,
        )

    return FaceProcessResponse(
        accepted=True,
        embedding_version=result.data["embedding_version"],
        embedding_dimension=result.data["embedding_dimension"],
        quality_score=result.data["quality_score"],
        embedding=result.data["embedding"],
    )


@router.post(
    "/analyze",
    response_model=FaceProcessResponse,
)
async def analyze_face(
    image: UploadFile = File(...),
) -> FaceProcessResponse:
    return await process_face(image)
