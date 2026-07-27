from __future__ import annotations

from pydantic import BaseModel
from typing import Optional, List
from .common import Evidence

class RepositoryContext(BaseModel):
    repo_id: str
    clone_url: Optional[str] = None
    default_branch: Optional[str] = None
    local_path: Optional[str] = None

class RepositoryScanResult(BaseModel):
    repo_id: str
    java_version: Optional[str] = None
    spring_boot_version: Optional[str] = None
    build_system: Optional[str] = None
    group_id: Optional[str] = None
    artifact_id: Optional[str] = None
    modules: List[str] = []
    evidence: List[Evidence] = []
