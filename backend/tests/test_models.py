import pytest
from uuid import uuid4
from datetime import datetime
from app.models import (
    Evidence,
    RepositoryScanResult,
    RepositoryContext,
    VersionUpdate,
    VersionBump,
    Approval,
    ExecutionPlan,
    PlanStep,
    ExecutionContext,
    ChangeSet,
    DependencyGraph,
    DependencyNode,
    DependencyEdge,
    ImpactAnalysis,
    ValidationResult,
    Report,
    AgentState,
)


def test_evidence_and_repository_models():
    ev = Evidence(type="file_snippet", source="/repo/DriverClient.java", snippet="@FeignClient", line_start=10, line_end=12)
    repo_scan = RepositoryScanResult(repo_id="owner/repo", java_version="17", modules=["module-a"], evidence=[ev])
    repo_ctx = RepositoryContext(repo_id="owner/repo", clone_url="https://github.com/owner/repo.git", default_branch="main")
    assert repo_scan.repo_id == "owner/repo"
    assert repo_scan.evidence[0].snippet == "@FeignClient"
    assert repo_ctx.clone_url.endswith("owner/repo.git")


def test_version_and_approval_models():
    vb = VersionBump(artifact="com.example:lib", from_version="1.0.0", to_version="1.1.0", reason="security fix")
    vu = VersionUpdate(repo_id="owner/service", producer_bumps=[vb], dry_run=False)
    ap = Approval(approver="alice", approved=True, approved_at=datetime.utcnow(), notes="Looks good")
    assert vu.repo_id == "owner/service"
    assert vu.producer_bumps[0].to_version == "1.1.0"
    assert ap.approved is True


def test_execution_models_and_changeset():
    plan_id = uuid4()
    step = PlanStep(order=1, repo_id="owner/service", actions=["create_branch", "apply_patch"], preconditions=[], evidence=[])
    plan = ExecutionPlan(id=plan_id, steps=[step], created_at=datetime.utcnow())
    ctx = ExecutionContext(workspace_root="/tmp/ws", dry_run=True)
    commit = {
        "message": "add field",
        "diff": "--- a/.. +++ b/..."
    }
    cs = ChangeSet(repo_id="owner/service", branch="mvr/changes-1", commits=[commit], files_modified=["src/main/java/CustomerDTO.java"], dry_run=True)
    assert plan.id == plan_id
    assert cs.repo_id == "owner/service"


def test_dependency_and_impact_models():
    node = DependencyNode(id="service-a", type="service")
    node2 = DependencyNode(id="service-b", type="service")
    edge = DependencyEdge(from_node="service-a", to_node="service-b")
    graph = DependencyGraph(nodes={"service-a": node, "service-b": node2}, edges=[edge])
    impact = ImpactAnalysis(affected_repos=[{"repo_id": "service-a", "reason": "dto change", "evidence": []}], affected_files=[], affected_apis=[], risk_level="MEDIUM")
    assert graph.nodes["service-a"].id == "service-a"
    assert impact.affected_repos[0]["repo_id"] == "service-a"


def test_validation_and_report_and_agentstate():
    val = ValidationResult(repo_id="service-a", build_status="SUCCESS", total_tests=10, passed=10)
    rpt = Report(report_id=uuid4(), change_request_id=uuid4(), executive_summary="ok", engineering_details="details")
    state = AgentState(change_request_id=uuid4())
    state.discovery.repositories.append(RepositoryScanResult(repo_id="x/y"))
    state.analysis.dependency_graph = DependencyGraph()
    state.execution.changesets.append(ChangeSet(repo_id="x/y", branch="b", commits=[], files_modified=[]))
    assert state.discovery.repositories[0].repo_id == "x/y"
    assert state.execution.changesets[0].branch == "b"
