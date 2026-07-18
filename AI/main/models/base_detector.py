from abc import ABC
from abc import abstractmethod

import numpy as np


class FaceDetector(ABC):

    @abstractmethod
    def detect(
        self,
        image: np.ndarray,
    ):
        ...