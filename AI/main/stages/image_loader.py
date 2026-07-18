from io import BytesIO

import cv2
import numpy as np
from PIL import UnidentifiedImageError
from PIL import Image
from PIL import ImageOps

from main.pipeline.base import PipelineStage
from main.pipeline.context import PipelineContext


class ImageLoaderStage(PipelineStage):

    def process(
        self,
        context: PipelineContext,
    ) -> PipelineContext:

        image_bytes = context.upload_file.file.read()

        try:
            pil_image = Image.open(BytesIO(image_bytes))
        except (UnidentifiedImageError, OSError):
            return context.reject(
                "INVALID_IMAGE",
                "The uploaded file could not be decoded.",
            )

        pil_image = ImageOps.exif_transpose(pil_image)
        pil_image = pil_image.convert("RGB")

        image = np.array(pil_image)

        image = cv2.cvtColor(
            image,
            cv2.COLOR_RGB2BGR,
        )

        context.image = image

        context.upload_file.file.seek(0)

        return context
