from main.core.config import Settings


def test_detection_size_list_parses_square_sizes() -> None:
    settings = Settings(FACE_DETECTION_SIZES="640, 960,1280")

    assert settings.FACE_DETECTION_SIZE_LIST == [(640, 640), (960, 960), (1280, 1280)]


def test_detection_size_list_has_default_when_empty() -> None:
    settings = Settings(FACE_DETECTION_SIZES="")

    assert settings.FACE_DETECTION_SIZE_LIST == [(640, 640)]
