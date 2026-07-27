from __future__ import annotations

from pydantic import BaseModel
from typing import Optional, List
from .common import Evidence

class VersionBump(BaseModel):
    artifact: str
    from_version: Optional[str] = None
    to_version: str
    reason: Optional[str] = None
    evidence: List[Evidence] = []

class VersionUpdate(BaseModel):
    repo_id: str
    producer_bumps: List[VersionBump] = []
    consumer_updates: List[VersionBump] = []
    dry_run: bool = True
