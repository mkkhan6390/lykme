from io import BytesIO
from pathlib import Path

from PIL import UnidentifiedImageError
from PIL import Image

from main.core.config import settings
from main.pipeline.base import PipelineStage
from main.pipeline.context import PipelineContext


class ImageValidatorStage(PipelineStage):

    def process(
        self,
        context: PipelineContext,
    ) -> PipelineContext:

        image = context.upload_file
        filename = image.filename or ""

        extension = (
            Path(filename)
            .suffix
            .replace(".", "")
            .lower()
        )

        supported = [
            x.strip()
            for x in settings.SUPPORTED_FORMATS.split(",")
        ]

        if extension not in supported:

            return context.reject(
                "UNSUPPORTED_FORMAT",
                "Only JPEG, PNG, and WEBP images are supported.",
            )

        contents = image.file.read()

        size = len(contents) / (1024 * 1024)

        if size > settings.MAX_IMAGE_SIZE_MB:

            return context.reject(
                "IMAGE_TOO_LARGE",
                f"Image must be {settings.MAX_IMAGE_SIZE_MB} MB or smaller.",
            )

        try:
            pil = Image.open(BytesIO(contents))
            pil.verify()
            pil = Image.open(BytesIO(contents))
        except (UnidentifiedImageError, OSError):
            return context.reject(
                "INVALID_IMAGE",
                "The uploaded file is not a valid image.",
            )

        width, height = pil.size

        if width < settings.MIN_WIDTH or height < settings.MIN_HEIGHT:
            return context.reject(
                "IMAGE_TOO_SMALL",
                f"Image must be at least {settings.MIN_WIDTH}x{settings.MIN_HEIGHT}.",
            )

        if width > settings.MAX_WIDTH or height > settings.MAX_HEIGHT:
            return context.reject(
                "IMAGE_TOO_LARGE",
                f"Image must be at most {settings.MAX_WIDTH}x{settings.MAX_HEIGHT}.",
            )

        context.data["width"] = width
        context.data["height"] = height
        context.data["format"] = (pil.format or extension).lower()
        context.data["size_mb"] = round(size, 2)
        context.data["filename"] = filename

        image.file.seek(0)

        return context
