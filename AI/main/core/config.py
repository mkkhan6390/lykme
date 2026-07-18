from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseSettings):
    APP_NAME: str = "LykMe AI Service"
    APP_VERSION: str = "1.0.0"
    APP_ENV: str = "development"

    HOST: str = "0.0.0.0"
    PORT: int = 8000

    LOG_LEVEL: str = "INFO"

    API_PREFIX: str = "/api/v1"
    MAX_IMAGE_SIZE_MB: int = 10

    MIN_WIDTH: int = 400
    MIN_HEIGHT: int = 400

    MAX_WIDTH: int = 6000
    MAX_HEIGHT: int = 6000

    FACE_MODEL_PACK: str = "buffalo_l"
    FACE_DETECTION_SIZES: str = "640,960,1280"

    SUPPORTED_FORMATS: str = "jpg,jpeg,png,webp"
    CORS_ORIGINS: str = (
        "http://localhost:3000,"
        "http://localhost:5173,"
        "http://localhost:8001,"
        "http://127.0.0.1:3000,"
        "http://127.0.0.1:5173,"
        "http://127.0.0.1:8001"
    )

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        case_sensitive=True,
    )

    @property
    def CORS_ORIGINS_LIST(self) -> list[str]:
        """Return configured browser origins for local test clients."""
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",") if origin.strip()]

    @property
    def FACE_DETECTION_SIZE_LIST(self) -> list[tuple[int, int]]:
        """Return square detector input sizes used for face detection retries."""
        sizes: list[tuple[int, int]] = []
        for value in self.FACE_DETECTION_SIZES.split(","):
            value = value.strip()
            if not value:
                continue
            size = int(value)
            sizes.append((size, size))
        return sizes or [(640, 640)]


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
