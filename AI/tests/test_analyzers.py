import numpy as np

from main.analyzers.brightness import BrightnessAnalyzer
from main.analyzers.blur import BlurAnalyzer
from main.analyzers.face_size import FaceSizeAnalyzer


def test_brightness_score_uses_value_channel() -> None:
    image = np.full((10, 10, 3), 128, dtype=np.uint8)

    assert BrightnessAnalyzer().score(image) == 128.0


def test_blur_score_is_numeric() -> None:
    image = np.zeros((10, 10, 3), dtype=np.uint8)

    assert BlurAnalyzer().score(image) >= 0.0


def test_face_size_score_is_area_ratio() -> None:
    image = np.zeros((100, 100, 3), dtype=np.uint8)
    bbox = np.array([0, 0, 50, 50])

    assert FaceSizeAnalyzer().score(bbox, image) == 0.25
