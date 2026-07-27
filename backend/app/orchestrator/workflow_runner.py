from __future__ import annotations

import logging
from typing import List, Dict, Any
from .registry import registry

logger = logging.getLogger(__name__)

class WorkflowOrchestrator:
    def __init__(self, agent_state_store, workspace_manager):
        self.agent_state_store = agent_state_store
        self.workspace_manager = workspace_manager

    def run_workflow(self, change_request_id: str, workflow: List[str]) -> Dict[str, Any]:
        logger.info("Starting workflow for %s", change_request_id)
        # Ensure state exists
        try:
            state = self.agent_state_store.get_state(change_request_id)
        except KeyError:
            raise

        for agent_name in workflow:
            logger.info("Running agent %s", agent_name)
            agent_callable = registry.get(agent_name)
            try:
                patch = agent_callable(change_request_id, self.agent_state_store, self.workspace_manager)
                if not isinstance(patch, dict):
                    logger.warning("Agent %s returned non-dict patch, ignoring", agent_name)
                    patch = {}
                self.agent_state_store.apply_patch(change_request_id, patch)
            except Exception as exc:  # catch and record failure
                logger.exception("Agent %s failed: %s", agent_name, exc)
                # mark state as failed
                try:
                    self.agent_state_store.apply_patch(change_request_id, {"status": "FAILED"})
                except Exception:
                    logger.exception("Failed to apply failure status to state")
                raise
        logger.info("Workflow completed for %s", change_request_id)
        return self.agent_state_store.get_state(change_request_id)
