import os
from pathlib import Path
from vcs.repo import is_repo, get_repo_root
from vcs.index import get_staged_files
from vcs.refs import get_head
from vcs.objects import Blob, Tree, Commit


def run_status():
    """Show working tree status."""
    if not is_repo():
        print("Not in a VCS repository.")
        return
    
    staged = get_staged_files()
    repo_root = get_repo_root()
    
    if repo_root is None:
        print("No repository found.")
        return
    
    all_files = []
    repo_root_path = Path(repo_root)
    for path in repo_root_path.rglob("*"):
        if path.is_file() and not str(path).startswith(".vcs"):
            rel_path = str(path.relative_to(repo_root_path))
            all_files.append(rel_path)
    
    staged_set = set(staged.keys())
    current_set = set(all_files)
    
    new_files = current_set - staged_set
    staged_files = staged_set & current_set
    
    print("Status:")
    print("-" * 30)
    
    if staged_files:
        print(f"\nStaged files ({len(staged_files)}):")
        for f in sorted(staged_files):
            print(f"  [S] {f}")
    
    if new_files:
        print(f"\nUntracked files ({len(new_files)}):")
        for f in sorted(new_files):
            print(f"  [?] {f}")
    
    if not staged_files and not new_files:
        print("\nNo changes.")
    
    commit_hash = get_head()
    if not commit_hash:
        print("\nNo commits yet.")
