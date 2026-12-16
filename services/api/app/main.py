
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from services.api.app.api.v1.endpoints import (
    health,
    root,
    projects,
    auth,
    scenarios,
    simulations,
    evaluations,
)

from services.api.app.core.config import settings


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Backend API for autonomous driving AI evaluation"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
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

app.include_router(
    simulations.router,
    prefix=settings.API_V1_PREFIX
)

app.include_router(
    evaluations.router,
    prefix=settings.API_V1_PREFIX
)
