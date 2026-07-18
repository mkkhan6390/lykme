from pydantic import BaseModel, Field


class FaceError(BaseModel):
    code: str
    message: str


class FaceProcessResponse(BaseModel):
    accepted: bool
    embedding_version: str | None = None
    embedding_dimension: int | None = None
    quality_score: float | None = None
    embedding: list[float] | None = None
    errors: list[FaceError] = Field(default_factory=list)


class FaceAnalysisResponse(BaseModel):
    success: bool
    width: int
    height: int
    format: str
    size_mb: float
    face_detected: bool
    confidence: float | None = None
