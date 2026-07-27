from __future__ import annotations

from pydantic import BaseModel
from typing import Dict, List
from .common import Evidence

class DependencyNode(BaseModel):
    id: str
    type: str
    metadata: Dict[str, str] = {}
    evidence: List[Evidence] = []

class DependencyEdge(BaseModel):
    from_node: str
    to_node: str
    evidence: List[Evidence] = []

class DependencyGraph(BaseModel):
    nodes: Dict[str, DependencyNode] = {}
    edges: List[DependencyEdge] = []
