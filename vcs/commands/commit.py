from vcs.repo import is_repo
from vcs.index import read_index, clear_index
from vcs.objects import Commit, Tree, Blob
from vcs.refs import get_head, set_head


def run_commit(message):
    """Create a new commit."""
    if not is_repo():
        print("Not in a VCS repository.")
        return
    
    if not message:
        print("Please provide a commit message.")
        return
    
    staged = read_index()
    if not staged:
        print("Nothing to commit. Use 'myvcs add' first.")
        return
    
    tree = Tree()
    for filename, blob_hash in staged.items():
        tree.add_entry(filename, blob_hash)
    
    tree_hash = tree.hash()
    
    parent = get_head()
    
    commit = Commit(tree_hash, message, parent=parent)
    commit_hash = commit.hash()
    
    set_head(commit_hash)
    
    clear_index()
    
    print(f"Committed: {message}")
    print(f"Commit hash: {commit_hash}")
