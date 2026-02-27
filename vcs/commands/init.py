import os
from pathlib import Path
from vcs.repo import get_vcs_path, is_repo


def run_init():
    """Initialize a new VCS repository."""
    if is_repo():
        print("Already initialized.")
        return
    
    vcs_path = Path.cwd() / ".vcs"
    vcs_path.mkdir(parents=True, exist_ok=False)
    
    (vcs_path / "objects").mkdir(exist_ok=False)
    
    head_path = vcs_path / "HEAD"
    head_path.write_text("", encoding='utf-8')
    
    index_path = vcs_path / "index"
    index_path.write_text("{}", encoding='utf-8')
    
    print("Initialized empty VCS repository.")
