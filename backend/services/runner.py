"""Pipeline execution engine — runs build steps sequentially."""

import random
import time
from datetime import datetime

from ..database import SessionLocal
from ..models import Pipeline, Run, StepResult


def execute_pipeline(run_id: str):
    """Execute all steps of a pipeline run (runs in background thread)."""
    db = SessionLocal()
    try:
        run = db.query(Run).filter(Run.id == run_id).first()
        if not run:
            return

        run.status = "running"
        run.started_at = datetime.utcnow()
        db.commit()

        log_lines = []
        all_passed = True

        step_results = (
            db.query(StepResult)
            .filter(StepResult.run_id == run_id)
            .order_by(StepResult.step_name)
            .all()
        )

        for step in step_results:
            if run.status == "cancelled":
                step.status = "skipped"
                db.commit()
                continue

            step.status = "running"
            step.started_at = datetime.utcnow()
            db.commit()

            # Simulate step execution
            duration = random.uniform(0.5, 2.0)
            time.sleep(duration)

            # 90% success rate for simulation
            success = random.random() < 0.9
            step.duration_seconds = int(duration)
            step.finished_at = datetime.utcnow()

            if success:
                step.status = "success"
                step.log = f"Step '{step.step_name}' completed successfully in {duration:.1f}s"
                log_lines.append(f"[PASS] {step.step_name} ({duration:.1f}s)")
            else:
                step.status = "failed"
                step.log = f"Step '{step.step_name}' failed: simulated build error"
                log_lines.append(f"[FAIL] {step.step_name} ({duration:.1f}s)")
                all_passed = False
                run.error_message = f"Step '{step.step_name}' failed"
                db.commit()
                # Mark remaining steps as skipped
                for remaining in step_results:
                    if remaining.status == "pending":
                        remaining.status = "skipped"
                break

            db.commit()

        run.status = "success" if all_passed else "failed"
        run.finished_at = datetime.utcnow()
        if run.started_at:
            run.duration_seconds = int((run.finished_at - run.started_at).total_seconds())
        run.log = "\n".join(log_lines)

        # Update pipeline status
        pipeline = db.query(Pipeline).filter(Pipeline.id == run.pipeline_id).first()
        if pipeline:
            pipeline.status = run.status

        db.commit()
    finally:
        db.close()
