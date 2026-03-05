"""AI analysis endpoints for build failure diagnosis."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Run
from ..schemas import AIAnalyzeRequest, AIAnalyzeResponse, AIOptimizeRequest, AIOptimizeResponse
from ..services.ai_analyzer import analyze_failure, optimize_pipeline

router = APIRouter(prefix="/api/v1/ai", tags=["ai"])


@router.post("/analyze", response_model=AIAnalyzeResponse)
def analyze_build_failure(req: AIAnalyzeRequest, db: Session = Depends(get_db)):
    """Analyze a failed build run and suggest fixes."""
    run = db.query(Run).filter(Run.id == req.run_id).first()

    error = req.error_message or (run.error_message if run else "")
    log = req.log or (run.log if run else "")

    result = analyze_failure(error, log)
    return result


@router.post("/optimize", response_model=AIOptimizeResponse)
def get_optimization_suggestions(req: AIOptimizeRequest, db: Session = Depends(get_db)):
    """Get optimization suggestions for a pipeline."""
    result = optimize_pipeline(req.pipeline_id, req.steps)
    return result
