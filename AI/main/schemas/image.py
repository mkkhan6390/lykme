from pydantic import BaseModel


class ImageValidationResponse(BaseModel):
    success: bool
    filename: str
    format: str
    width: int
    height: int
    size_mb: float