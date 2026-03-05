"""SQLAlchemy ORM models for FlowCI."""

import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime, Enum, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from .database import Base


def gen_id():
    return str(uuid.uuid4())


class Pipeline(Base):
    __tablename__ = "pipelines"

    id = Column(String, primary_key=True, default=gen_id)
    name = Column(String(100), unique=True, nullable=False)
    repo_url = Column(String(500), default="")
    branch = Column(String(100), default="main")
    language = Column(String(50), default="python")
    status = Column(String(20), default="idle")  # idle, running, success, failed
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    runs = relationship("Run", back_populates="pipeline", cascade="all, delete-orphan")
    steps = relationship("PipelineStep", back_populates="pipeline", cascade="all, delete-orphan")


class PipelineStep(Base):
    __tablename__ = "pipeline_steps"

    id = Column(String, primary_key=True, default=gen_id)
    pipeline_id = Column(String, ForeignKey("pipelines.id"), nullable=False)
    name = Column(String(100), nullable=False)
    command = Column(Text, default="")
    order = Column(Integer, default=0)

    pipeline = relationship("Pipeline", back_populates="steps")


class Run(Base):
    __tablename__ = "runs"

    id = Column(String, primary_key=True, default=gen_id)
    pipeline_id = Column(String, ForeignKey("pipelines.id"), nullable=False)
    run_number = Column(Integer, nullable=False)
    status = Column(String(20), default="queued")  # queued, running, success, failed, cancelled
    trigger = Column(String(50), default="manual")  # manual, push, schedule
    started_at = Column(DateTime, nullable=True)
    finished_at = Column(DateTime, nullable=True)
    duration_seconds = Column(Integer, nullable=True)
    log = Column(Text, default="")
    error_message = Column(Text, default="")
    created_at = Column(DateTime, default=datetime.utcnow)

    pipeline = relationship("Pipeline", back_populates="runs")
    step_results = relationship("StepResult", back_populates="run", cascade="all, delete-orphan")


class StepResult(Base):
    __tablename__ = "step_results"

    id = Column(String, primary_key=True, default=gen_id)
    run_id = Column(String, ForeignKey("runs.id"), nullable=False)
    step_name = Column(String(100), nullable=False)
    status = Column(String(20), default="pending")  # pending, running, success, failed, skipped
    log = Column(Text, default="")
    duration_seconds = Column(Integer, nullable=True)
    started_at = Column(DateTime, nullable=True)
    finished_at = Column(DateTime, nullable=True)

    run = relationship("Run", back_populates="step_results")
