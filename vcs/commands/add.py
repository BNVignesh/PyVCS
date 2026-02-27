import os
from pathlib import Path
from vcs.repo import is_repo, get_repo_root
from vcs.objects import Blob
from vcs.index import add_to_index, read_index


def get_all_files():
    """Get all files in the repository, excluding .vcs folder and __pycache__."""
    repo_root = get_repo_root()
    if repo_root is None:
        return []
    
    repo_root_path = Path(repo_root)
    files = []
    
    for path in repo_root_path.rglob("*"):
        if path.is_file():
            rel_path = str(path.relative_to(repo_root_path))
            if rel_path.startswith(".vcs"):
                continue
            if "__pycache__" in rel_path:
                continue
            if rel_path.endswith(".pyc"):
                continue
            files.append(rel_path)
    
    return files


def run_add(filenames):
    """Add files to the staging area."""
    if not is_repo():
        print("Not in a VCS repository. Run 'myvcs init' first.")
        return
    
    if not filenames:
        print("No files specified.")
        return
    
    repo_root = get_repo_root()
    files_to_add = []
    
    for filename in filenames:
        if filename == ".":
            files_to_add = get_all_files()
            break
        
        file_path = Path(filename)
        
        if not file_path.exists():
            print(f"File not found: {filename}")
            continue
        
        if not file_path.is_file():
            print(f"Not a file: {filename}")
            continue
        
        files_to_add.append(filename)
    
    for filename in files_to_add:
        file_path = Path(filename)
        
        blob = Blob.from_file(file_path)
        blob_hash = blob.hash()
        
        add_to_index(str(file_path), blob_hash)
        print(f"Added: {filename}")
