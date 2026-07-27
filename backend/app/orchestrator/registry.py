from __future__ import annotations

from typing import Dict, Callable, Any

class AgentRegistry:
    def __init__(self):
        self._registry: Dict[str, Callable[[str, Any, Any], Dict[str, Any]]] = {}

    def register(self, name: str, agent_callable: Callable[[str, Any, Any], Dict[str, Any]]) -> None:
        if name in self._registry:
            raise KeyError(f"Agent already registered: {name}")
        self._registry[name] = agent_callable

    def get(self, name: str) -> Callable[[str, Any, Any], Dict[str, Any]]:
        agent = self._registry.get(name)
        if agent is None:
            raise KeyError(f"Agent not found: {name}")
        return agent

    def list(self) -> list[str]:
        return list(self._registry.keys())

# singleton registry for MVP
registry = AgentRegistry()
