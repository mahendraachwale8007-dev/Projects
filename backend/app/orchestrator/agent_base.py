from __future__ import annotations

from typing import Callable, Dict, Any, Protocol

class AgentCallable(Protocol):
    def __call__(self, change_request_id: str, agent_state_store: Any, workspace_manager: Any) -> Dict[str, Any]:
        ...

class BaseAgent:
    """Base class for agents. Subclasses should implement run()."""
    name: str

    def __init__(self, name: str):
        self.name = name

    def run(self, change_request_id: str, agent_state_store: Any, workspace_manager: Any) -> Dict[str, Any]:
        raise NotImplementedError("Agents must implement run()")
