from fastapi import APIRouter, File, HTTPException, UploadFile

from main.pipeline.context import PipelineContext
from main.pipeline.pipeline import Pipeline
from main.stages.image_validator import ImageValidatorStage

router = APIRouter(
    prefix="/images",
    tags=["Images"],
)

@router.post("/validate")
async def validate(image: UploadFile = File(...)):

    context = PipelineContext(upload_file=image)

    pipeline = Pipeline()

    pipeline.add_stage(ImageValidatorStage())

    result = pipeline.execute(context)

    if not result.accepted:

        raise HTTPException(
            status_code=400,
            detail=result.errors
        )

    return result.data
