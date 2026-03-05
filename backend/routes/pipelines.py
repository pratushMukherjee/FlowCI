"""Pipeline CRUD endpoints."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Pipeline, PipelineStep
from ..schemas import PipelineCreate, PipelineList, PipelineResponse

router = APIRouter(prefix="/api/v1/pipelines", tags=["pipelines"])


@router.post("", response_model=PipelineResponse, status_code=201)
def create_pipeline(req: PipelineCreate, db: Session = Depends(get_db)):
    existing = db.query(Pipeline).filter(Pipeline.name == req.name).first()
    if existing:
        raise HTTPException(status_code=409, detail="Pipeline name already exists")

    pipeline = Pipeline(name=req.name, repo_url=req.repo_url, branch=req.branch, language=req.language)
    db.add(pipeline)
    db.flush()

    for i, step in enumerate(req.steps):
        db.add(PipelineStep(
            pipeline_id=pipeline.id,
            name=step.name,
            command=step.command,
            order=step.order or i,
        ))

    db.commit()
    db.refresh(pipeline)
    return pipeline


@router.get("", response_model=PipelineList)
def list_pipelines(db: Session = Depends(get_db)):
    pipelines = db.query(Pipeline).order_by(Pipeline.created_at.desc()).all()
    return PipelineList(pipelines=pipelines, total=len(pipelines))


@router.get("/{pipeline_id}", response_model=PipelineResponse)
def get_pipeline(pipeline_id: str, db: Session = Depends(get_db)):
    pipeline = db.query(Pipeline).filter(Pipeline.id == pipeline_id).first()
    if not pipeline:
        raise HTTPException(status_code=404, detail="Pipeline not found")
    return pipeline


@router.delete("/{pipeline_id}", status_code=204)
def delete_pipeline(pipeline_id: str, db: Session = Depends(get_db)):
    pipeline = db.query(Pipeline).filter(Pipeline.id == pipeline_id).first()
    if not pipeline:
        raise HTTPException(status_code=404, detail="Pipeline not found")
    db.delete(pipeline)
    db.commit()


@router.patch("/{pipeline_id}", response_model=PipelineResponse)
def update_pipeline(pipeline_id: str, req: dict, db: Session = Depends(get_db)):
    pipeline = db.query(Pipeline).filter(Pipeline.id == pipeline_id).first()
    if not pipeline:
        raise HTTPException(status_code=404, detail="Pipeline not found")

    for key in ["name", "repo_url", "branch", "language"]:
        if key in req:
            setattr(pipeline, key, req[key])

    db.commit()
    db.refresh(pipeline)
    return pipeline
