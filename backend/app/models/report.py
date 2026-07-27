from __future__ import annotations

from pydantic import BaseModel
from typing import List, Optional
from uuid import UUID
from datetime import datetime
from .common import Evidence

class Report(BaseModel):
    report_id: UUID
    change_request_id: UUID
    executive_summary: str
    engineering_details: str
    artifacts: List[str] = []
    created_at: datetime = datetime.utcnow()
    evidence: List[Evidence] = []
