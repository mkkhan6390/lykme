import sys
from loguru import logger
from main.core.config import settings


logger.remove()

logger.add(
    sys.stdout,
    level=settings.LOG_LEVEL,
    colorize=True,
    backtrace=True,
    diagnose=False,
)

__all__ = ["logger"]