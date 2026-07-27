import tempfile
import shutil
from pathlib import Path
from typing import Optional

class WorkspaceManager:
    """Manages ephemeral workspaces for repository clones in MVP."""
    def __init__(self, root: Optional[str] = None):
        self.root = Path(root) if root else Path(tempfile.gettempdir()) / "mvr_workspaces"
        self.root.mkdir(parents=True, exist_ok=True)

    def create_workspace(self, repo_id: str) -> Path:
        path = self.root / repo_id.replace("/", "_")
        if path.exists():
            # clean up existing workspace
            shutil.rmtree(path)
        path.mkdir(parents=True, exist_ok=True)
        return path

    def get_workspace(self, repo_id: str) -> Path:
        path = self.root / repo_id.replace("/", "_")
        if not path.exists():
            raise FileNotFoundError("Workspace not found")
        return path

    def cleanup_workspace(self, repo_id: str) -> None:
        path = self.root / repo_id.replace("/", "_")
        if path.exists():
            shutil.rmtree(path)
