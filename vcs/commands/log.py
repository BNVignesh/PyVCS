from vcs.repo import is_repo
from vcs.refs import get_head
from vcs.objects import Commit


def run_log():
    """Show commit history."""
    if not is_repo():
        print("Not in a VCS repository.")
        return
    
    commit_hash = get_head()
    if not commit_hash:
        print("No commits yet.")
        return
    
    print("Commit history:")
    print("-" * 40)
    
    while commit_hash:
        commit = Commit.from_hash(commit_hash)
        if not commit:
            break
        
        print(f"Commit: {commit_hash}")
        print(f"Author: {commit.get_author()}")
        print(f"Date:   {commit.get_timestamp()}")
        print(f"Message: {commit.get_message()}")
        print("-" * 40)
        
        commit_hash = commit.get_parent()
    
    if not commit_hash:
        print("(end of history)")
