from datetime import UTC, datetime
from enum import StrEnum
from pathlib import Path
from uuid import uuid4

from pydantic import BaseModel, Field


class ReportState(StrEnum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class ReportCreate(BaseModel):
    name: str = Field(default="sample-report", min_length=1, max_length=100)


class Report(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    status: ReportState = ReportState.PENDING
    progress: int = Field(default=0, ge=0, le=100)
    parameters: ReportCreate
    file_path: Path | None = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class ReportCreated(BaseModel):
    report_id: str
    status: ReportState


class ReportStatus(BaseModel):
    status: ReportState
    progress: int = Field(ge=0, le=100)
