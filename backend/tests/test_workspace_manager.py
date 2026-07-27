from app.runtime.workspace_manager import WorkspaceManager
from pathlib import Path


def test_workspace_create_and_cleanup(tmp_path):
    wm = WorkspaceManager(root=str(tmp_path))
    repo_id = "owner/repo"
    p = wm.create_workspace(repo_id)
    assert p.exists()
    assert p.is_dir()
    # create a file inside
    fp = p / "README.md"
    fp.write_text("hello")
    wm.cleanup_workspace(repo_id)
    assert not p.exists()
