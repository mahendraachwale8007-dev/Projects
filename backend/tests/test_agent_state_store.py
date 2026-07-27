import pytest
import uuid
from app.runtime.agent_state_store import InMemoryAgentStateStore

def test_create_and_get_state():
    store = InMemoryAgentStateStore()
    crid = str(uuid.uuid4())
    state = store.create_state(crid, {"change_request": {"id": crid}})
    assert state["change_request"]["id"] == crid
    fetched = store.get_state(crid)
    assert fetched["change_request"]["id"] == crid

def test_apply_patch_increments_version():
    store = InMemoryAgentStateStore()
    crid = str(uuid.uuid4())
    store.create_state(crid, {"change_request": {"id": crid}})
    s1 = store.get_state(crid)
    v1 = s1["metadata"]["state_version"]
    store.apply_patch(crid, {"repositories": [{"repo_id": "a/b"}]})
    s2 = store.get_state(crid)
    v2 = s2["metadata"]["state_version"]
    assert v2 == v1 + 1
    assert s2["repositories"][0]["repo_id"] == "a/b"
