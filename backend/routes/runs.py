"""Build run management endpoints."""

import threading
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Pipeline, Run, StepResult
from ..schemas import RunList, RunResponse, RunTrigger
from ..services.runner import execute_pipeline

router = APIRouter(prefix="/api/v1", tags=["runs"])


@router.post("/pipelines/{pipeline_id}/runs", response_model=RunResponse, status_code=201)
def trigger_run(pipeline_id: str, req: RunTrigger = RunTrigger(), db: Session = Depends(get_db)):
    pipeline = db.query(Pipeline).filter(Pipeline.id == pipeline_id).first()
    if not pipeline:
        raise HTTPException(status_code=404, detail="Pipeline not found")

    # Get next run number
    last_run = (
        db.query(Run)
        .filter(Run.pipeline_id == pipeline_id)
        .order_by(Run.run_number.desc())
        .first()
    )
    run_number = (last_run.run_number + 1) if last_run else 1

    run = Run(
        pipeline_id=pipeline_id,
        run_number=run_number,
        status="queued",
        trigger=req.trigger,
    )
    db.add(run)
    db.flush()  # Assign run.id before creating step results

    # Create step results for each pipeline step
    for step in sorted(pipeline.steps, key=lambda s: s.order):
        db.add(StepResult(run_id=run.id, step_name=step.name, status="pending"))

    pipeline.status = "running"
    db.commit()
    db.refresh(run)

    # Execute pipeline in background
    run_id = run.id
    threading.Thread(target=execute_pipeline, args=(run_id,), daemon=True).start()

    return run


@router.get("/pipelines/{pipeline_id}/runs", response_model=RunList)
def list_runs(pipeline_id: str, limit: int = 20, db: Session = Depends(get_db)):
    runs = (
        db.query(Run)
        .filter(Run.pipeline_id == pipeline_id)
        .order_by(Run.run_number.desc())
        .limit(limit)
        .all()
    )
    return RunList(runs=runs, total=len(runs))


@router.get("/runs/{run_id}", response_model=RunResponse)
def get_run(run_id: str, db: Session = Depends(get_db)):
    run = db.query(Run).filter(Run.id == run_id).first()
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")
    return run


@router.post("/runs/{run_id}/cancel", response_model=RunResponse)
def cancel_run(run_id: str, db: Session = Depends(get_db)):
    run = db.query(Run).filter(Run.id == run_id).first()
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")
    if run.status not in ("queued", "running"):
        raise HTTPException(status_code=400, detail="Run cannot be cancelled")

    run.status = "cancelled"
    run.finished_at = datetime.utcnow()
    db.commit()
    db.refresh(run)
    return run
