from pathlib import Path
from vcs.repo import get_vcs_path


def get_head_path():
    """Get path to HEAD file."""
    vcs_path = get_vcs_path()
    if vcs_path is None:
        return None
    return vcs_path / "HEAD"


def get_head():
    """Get the current commit hash from HEAD."""
    head_path = get_head_path()
    if head_path is None or not head_path.exists():
        return None
    
    content = head_path.read_text(encoding='utf-8').strip()
    return content if content else None


def set_head(commit_hash):
    """Set HEAD to a commit hash."""
    head_path = get_head_path()
    if head_path is None:
        raise ValueError("Not in a VCS repository")
    
    head_path.write_text(commit_hash, encoding='utf-8')


def is_head_detached():
    """Check if HEAD is detached (pointing directly to a commit)."""
    head = get_head()
    if head is None:
        return False
    return len(head) == 40
