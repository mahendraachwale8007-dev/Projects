"""
Orchestrator stub for LangGraph-based workflows in MVP.
This module provides a minimal synchronous orchestrator to register agents and run them in sequence.
Agents are callables that accept (change_request_id, agent_state_store, workspace_manager) and return a patch dict.
"""
from typing import Callable, List, Dict, Any

AgentCallable = Callable[[str, Any, Any], Dict[str, Any]]

class SimpleOrchestrator:
    def __init__(self, agents: List[AgentCallable]):
        self.agents = agents

    def run(self, change_request_id: str, agent_state_store, workspace_manager) -> Dict[str, Any]:
        aggregated_patches: Dict[str, Any] = {}
        for agent in self.agents:
            patch = agent(change_request_id, agent_state_store, workspace_manager)
            # apply patch
            agent_state_store.apply_patch(change_request_id, patch)
            aggregated_patches.update(patch)
        return agent_state_store.get_state(change_request_id)
