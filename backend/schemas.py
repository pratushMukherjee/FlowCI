"""Pydantic schemas for request/response validation."""

from datetime import datetime

from pydantic import BaseModel, Field


# --- Pipeline ---
class PipelineCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    repo_url: str = ""
    branch: str = "main"
    language: str = "python"
    steps: list["StepCreate"] = []


class StepCreate(BaseModel):
    name: str
    command: str = ""
    order: int = 0


class PipelineResponse(BaseModel):
    id: str
    name: str
    repo_url: str
    branch: str
    language: str
    status: str
    created_at: datetime
    updated_at: datetime
    steps: list["StepResponse"] = []

    model_config = {"from_attributes": True}


class StepResponse(BaseModel):
    id: str
    name: str
    command: str
    order: int

    model_config = {"from_attributes": True}


class PipelineList(BaseModel):
    pipelines: list[PipelineResponse]
    total: int


# --- Run ---
class RunTrigger(BaseModel):
    trigger: str = "manual"


class RunResponse(BaseModel):
    id: str
    pipeline_id: str
    run_number: int
    status: str
    trigger: str
    started_at: datetime | None = None
    finished_at: datetime | None = None
    duration_seconds: int | None = None
    log: str = ""
    error_message: str = ""
    created_at: datetime
    step_results: list["StepResultResponse"] = []

    model_config = {"from_attributes": True}


class StepResultResponse(BaseModel):
    id: str
    step_name: str
    status: str
    log: str = ""
    duration_seconds: int | None = None

    model_config = {"from_attributes": True}


class RunList(BaseModel):
    runs: list[RunResponse]
    total: int


# --- AI ---
class AIAnalyzeRequest(BaseModel):
    run_id: str
    error_message: str = ""
    log: str = ""


class AIAnalyzeResponse(BaseModel):
    root_cause: str
    suggested_fix: str
    confidence: float
    category: str


class AIOptimizeRequest(BaseModel):
    pipeline_id: str
    steps: list[str] = []


class AIOptimizeResponse(BaseModel):
    recommendations: list[str]
    estimated_speedup: str


# --- Health ---
class HealthResponse(BaseModel):
    status: str
    service: str
    version: str
    db_connected: bool
    cache_connected: bool
