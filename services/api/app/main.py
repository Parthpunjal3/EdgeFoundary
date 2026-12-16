
from fastapi import FastAPI

from services.api.app.api.v1.endpoints import (
    health,
    root,
    projects,
    auth,
    scenarios
)

from services.api.app.core.config import settings


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Backend API for autonomous driving AI evaluation"
)


app.include_router(root.router)
app.include_router(health.router)

app.include_router(
    projects.router,
    prefix=settings.API_V1_PREFIX
)

app.include_router(
    auth.router,
    prefix=settings.API_V1_PREFIX
)

app.include_router(
    scenarios.router,
    prefix=settings.API_V1_PREFIX
)
