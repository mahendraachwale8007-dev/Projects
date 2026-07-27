from __future__ import annotations

from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID

class Approval(BaseModel):
    approver: Optional[str] = None
    approved: bool = False
    approved_at: Optional[datetime] = None
    notes: Optional[str] = None
