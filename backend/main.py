"""FlowCI Backend — FastAPI application."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import init_db
from .routes import ai, pipelines, runs
from .schemas import HealthResponse
from .services.cache import cache

app = FastAPI(
    title="FlowCI API",
    description="AI-powered CI/CD pipeline dashboard and orchestrator",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(pipelines.router)
app.include_router(runs.router)
app.include_router(ai.router)


@app.on_event("startup")
def startup():
    init_db()


@app.get("/health", response_model=HealthResponse)
def health_check():
    return HealthResponse(
        status="healthy",
        service="FlowCI API",
        version="1.0.0",
        db_connected=True,
        cache_connected=cache.is_connected(),
    )


@app.get("/")
def root():
    return {"service": "FlowCI", "version": "1.0.0", "docs": "/docs"}
