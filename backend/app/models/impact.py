from __future__ import annotations

from pydantic import BaseModel
from typing import List
from .common import Evidence

class ImpactedFile(BaseModel):
    repo_id: str
    file_path: str
    reason: str
    evidence: List[Evidence] = []

class ImpactedRepo(BaseModel):
    repo_id: str
    reason: str
    evidence: List[Evidence] = []

class ImpactAnalysis(BaseModel):
    affected_repos: List[ImpactedRepo] = []
    affected_files: List[ImpactedFile] = []
    affected_apis: List[str] = []
    risk_level: str | None = None
    summary: str | None = None
