import os
from pathlib import Path
from vcs.repo import is_repo, get_repo_root
from vcs.refs import get_head, set_head
from vcs.objects import Commit, Tree, Blob


def run_checkout(commit_spec):
    """Checkout a commit or reset to a commit."""
    if not is_repo():
        print("Not in a VCS repository.")
        return
    
    if not commit_spec:
        print("Please specify a commit.")
        return
    
    commit_hash = None
    
    if len(commit_spec) == 40:
        commit_hash = commit_spec
    else:
        current_head = get_head()
        if current_head and current_head.startswith(commit_spec):
            commit_hash = current_head
        else:
            print(f"Commit not found: {commit_spec}")
            return
    
    commit = Commit.from_hash(commit_hash)
    if not commit:
        print(f"Invalid commit: {commit_spec}")
        return
    
    tree = Tree.from_hash(commit.get_tree())
    if not tree:
        print("Commit has no tree.")
        return
    
    repo_root = get_repo_root()
    
    for filename, blob_hash in tree.get_entries().items():
        blob = Blob.from_hash(blob_hash)
        if blob:
            file_path = repo_root / filename
            file_path.parent.mkdir(parents=True, exist_ok=True)
            file_path.write_bytes(blob.get_content())
    
    set_head(commit_hash)
    
    print(f"Checked out: {commit_hash[:8]}")
