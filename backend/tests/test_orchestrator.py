import pytest
from uuid import uuid4
from app.runtime.agent_state_store import InMemoryAgentStateStore
from app.runtime.workspace_manager import WorkspaceManager
from app.orchestrator.registry import registry
from app.orchestrator.workflow_runner import WorkflowOrchestrator


def agent_a(change_request_id, store, wm):
    return {"a": 1}


def agent_b(change_request_id, store, wm):
    # read and augment
    state = store.get_state(change_request_id)
    prev = state.get("a", 0)
    return {"b": prev + 1}


def agent_c(change_request_id, store, wm):
    return {"c": 3}


def failing_agent(change_request_id, store, wm):
    raise RuntimeError("boom")


def test_workflow_sequence_and_state_application():
    store = InMemoryAgentStateStore()
    wm = WorkspaceManager()
    orchestrator = WorkflowOrchestrator(store, wm)

    crid = str(uuid4())
    store.create_state(crid, {"change_request": {"id": crid}})

    # register agents
    registry.register("agent_a", agent_a)
    registry.register("agent_b", agent_b)
    registry.register("agent_c", agent_c)

    wf = ["agent_a", "agent_b", "agent_c"]
    final = orchestrator.run_workflow(crid, wf)

    assert final.get("a") == 1
    assert final.get("b") == 2
    assert final.get("c") == 3


def test_workflow_failure_sets_state_failed():
    store = InMemoryAgentStateStore()
    wm = WorkspaceManager()
    orchestrator = WorkflowOrchestrator(store, wm)

    crid = str(uuid4())
    store.create_state(crid, {"change_request": {"id": crid}})

    # register failing agent
    registry.register("failing", failing_agent)

    with pytest.raises(RuntimeError):
        orchestrator.run_workflow(crid, ["failing"]) 

    state = store.get_state(crid)
    assert state.get("status") == "FAILED"
