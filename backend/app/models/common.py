from __future__ import annotations

from pydantic import BaseModel, Field
from typing import Literal, Optional
from datetime import datetime
from uuid import UUID

class Evidence(BaseModel):
    type: Literal["file_snippet", "pom_fragment", "mvn_log", "llm_reasoning", "surefire_report"]
    source: str
    snippet: str
    line_start: Optional[int] = None
    line_end: Optional[int] = None
    confidence: Optional[float] = None

class ActivityLog(BaseModel):
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    agent: str
    message: str
    details: Optional[dict] = None
    evidence: list[Evidence] = []

class StateMeta(BaseModel):
    state_version: int = 0
    last_updated_at: Optional[datetime] = None

from enum import Enum

class ChangeRequestStatus(str, Enum):
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    AWAITING_APPROVAL = "AWAITING_APPROVAL"
    VALIDATING = "VALIDATING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

class ChangeType(str, Enum):
    ADD_DTO_FIELD = "ADD_DTO_FIELD"
    RENAME_DTO_PROPERTY = "RENAME_DTO_PROPERTY"
    UPGRADE_LIBRARY = "UPGRADE_LIBRARY"
    OTHER = "OTHER"
