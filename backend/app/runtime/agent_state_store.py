from typing import Dict, Any, Optional
import threading
import copy

class InMemoryAgentStateStore:
    """Simple in-memory AgentState store for MVP.

    Stores state per change_request_id. Provides atomic apply_patch semantics and
    returns only modified fields.
    """
    def __init__(self):
        self._store: Dict[str, Dict[str, Any]] = {}
        self._locks: Dict[str, threading.Lock] = {}

    def _get_lock(self, key: str) -> threading.Lock:
        if key not in self._locks:
            self._locks[key] = threading.Lock()
        return self._locks[key]

    def create_state(self, change_request_id: str, initial_state: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        with self._get_lock(change_request_id):
            if change_request_id in self._store:
                raise KeyError("State already exists")
            state = initial_state or {}
            # initialize version
            state.setdefault("metadata", {})
            state["metadata"].setdefault("state_version", 0)
            self._store[change_request_id] = copy.deepcopy(state)
            return copy.deepcopy(self._store[change_request_id])

    def get_state(self, change_request_id: str) -> Dict[str, Any]:
        with self._get_lock(change_request_id):
            state = self._store.get(change_request_id)
            if state is None:
                raise KeyError("State not found")
            return copy.deepcopy(state)

    def apply_patch(self, change_request_id: str, patch: Dict[str, Any]) -> Dict[str, Any]:
        """Apply a patch (only modified fields) to the stored state atomically and increment version.

        Returns the new state copy.
        """
        with self._get_lock(change_request_id):
            if change_request_id not in self._store:
                raise KeyError("State not found")
            state = self._store[change_request_id]
            # shallow update of top-level keys only for MVP
            for k, v in patch.items():
                state[k] = v
            state.setdefault("metadata", {})
            state["metadata"]["state_version"] = state["metadata"].get("state_version", 0) + 1
            return copy.deepcopy(state)

    def delete_state(self, change_request_id: str) -> None:
        with self._get_lock(change_request_id):
            if change_request_id in self._store:
                del self._store[change_request_id]
