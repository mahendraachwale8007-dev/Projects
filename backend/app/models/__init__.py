from pathlib import Path
from typing import Dict, Any

# Minimal models placeholder (Phase 1)

def empty_agent_state() -> Dict[str, Any]:
    return {
        "change_request": {},
        "repositories": [],
        "dependency_graph": {},
        "impact_analysis": {},
        "execution_plan": {},
        "changesets": {},
        "versions": {},
        "validation_results": {},
        "report": {},
        "metadata": {"state_version": 0}
    }
