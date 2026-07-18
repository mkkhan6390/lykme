from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from main.api.faces import router as faces_router
from main.api.health import router as health_router
from main.api.image import router as image_router
from main.core.config import settings


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS_LIST,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    faces_router,
    prefix=settings.API_PREFIX,
)
app.include_router(
    health_router,
    prefix=settings.API_PREFIX,
)
app.include_router(
    image_router,
    prefix=settings.API_PREFIX,
)

