import os
from pathlib import Path

VCS_DIR = ".vcs"


def find_repo_root(start_path=None):
    """Find the VCS repository root by searching for .vcs folder."""
    if start_path is None:
        start_path = os.getcwd()
    
    path = Path(start_path).resolve()
    
    while True:
        if (path / VCS_DIR).is_dir():
            return path
        parent = path.parent
        if parent == path:
            break
        path = parent
    
    return None


def get_vcs_path(repo_root=None):
    """Get the path to .vcs directory."""
    if repo_root is None:
        repo_root = find_repo_root()
    if repo_root is None:
        return None
    return repo_root / VCS_DIR


def is_repo():
    """Check if current directory is inside a VCS repository."""
    return find_repo_root() is not None


def get_repo_root():
    """Get the root of the VCS repository."""
    return find_repo_root()
