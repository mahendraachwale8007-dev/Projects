from __future__ import annotations

from pydantic import BaseModel
from typing import List, Optional
from .common import Evidence
from uuid import UUID
from datetime import datetime

class PlanStep(BaseModel):
    order: int
    repo_id: str
    actions: List[str] = []
    preconditions: List[str] = []
    evidence: List[Evidence] = []

class ExecutionPlan(BaseModel):
    id: UUID
    steps: List[PlanStep] = []
    validation_gates: List[str] = []
    created_at: datetime
    evidence: List[Evidence] = []

class ExecutionContext(BaseModel):
    workspace_root: Optional[str] = None
    dry_run: bool = True
    created_at: datetime | None = None

class ChangeCommit(BaseModel):
    message: str
    diff: str

class ChangeSet(BaseModel):
    repo_id: str
    branch: str
    commits: List[ChangeCommit] = []
    files_modified: List[str] = []
    dry_run: bool = True
    evidence: List[Evidence] = []
