from dataclasses import dataclass, field
from typing import Any

from fastapi import UploadFile
import numpy as np


@dataclass
class PipelineContext:
    """
    Shared object passed through every pipeline stage.
    """

    upload_file: UploadFile

    image: np.ndarray | None = None

    selected_face: Any | None = None

    aligned_face: np.ndarray | None = None

    embedding: np.ndarray | None = None

    data: dict[str, Any] = field(default_factory=dict)

    errors: list[dict[str, str]] = field(default_factory=list)

    accepted: bool = True

    def reject(self, code: str, message: str) -> "PipelineContext":
        """Mark the pipeline as rejected and attach a public error."""
        self.accepted = False
        self.errors.append({"code": code, "message": message})
        return self
