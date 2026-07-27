from __future__ import annotations

from pydantic import BaseModel
from typing import List
from .common import Evidence, ActivityLog, StateMeta, ChangeRequestStatus, ChangeType
from .repository import RepositoryScanResult, RepositoryContext
from .analysis import DependencyGraph, ImpactAnalysis
from .execution import ExecutionPlan, ChangeSet, ExecutionContext
from .version import VersionUpdate
from .validation import ValidationResult
from .report import Report

from datetime import datetime
from uuid import UUID

class DiscoveryState(BaseModel):
    repositories: List[RepositoryScanResult] = []
    contexts: List[RepositoryContext] = []
    logs: List[ActivityLog] = []

class AnalysisState(BaseModel):
    dependency_graph: DependencyGraph | None = None
    impact: ImpactAnalysis | None = None
    logs: List[ActivityLog] = []

class PlanningState(BaseModel):
    execution_plan: ExecutionPlan | None = None
    execution_context: ExecutionContext | None = None
    logs: List[ActivityLog] = []

class ExecutionState(BaseModel):
    changesets: List[ChangeSet] = []
    versions: List[VersionUpdate] = []
    logs: List[ActivityLog] = []

class ValidationState(BaseModel):
    results: List[ValidationResult] = []
    logs: List[ActivityLog] = []

class ReportState(BaseModel):
    report: Report | None = None
    logs: List[ActivityLog] = []

class AgentState(BaseModel):
    change_request_id: UUID
    change_type: ChangeType | None = None
    status: ChangeRequestStatus = ChangeRequestStatus.PENDING
    discovery: DiscoveryState = DiscoveryState()
    analysis: AnalysisState = AnalysisState()
    planning: PlanningState = PlanningState()
    execution: ExecutionState = ExecutionState()
    validation: ValidationState = ValidationState()
    report: ReportState = ReportState()
    activity_logs: List[ActivityLog] = []
    metadata: StateMeta | None = StateMeta()

    class Config:
        arbitrary_types_allowed = True
