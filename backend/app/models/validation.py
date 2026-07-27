from __future__ import annotations

from pydantic import BaseModel
from typing import List, Optional
from .common import Evidence

class ValidationResult(BaseModel):
    repo_id: str
    build_status: str
    total_tests: int = 0
    passed: int = 0
    failed: int = 0
    skipped: int = 0
    failing_tests: List[str] = []
    logs: Optional[str] = None
    evidence: List[Evidence] = []
