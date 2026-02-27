import json
from pathlib import Path
from vcs.repo import get_vcs_path


def get_index_path():
    """Get path to index file."""
    vcs_path = get_vcs_path()
    if vcs_path is None:
        return None
    return vcs_path / "index"


def read_index():
    """Read the staging area (index)."""
    index_path = get_index_path()
    if index_path is None or not index_path.exists():
        return {}
    
    content = index_path.read_text(encoding='utf-8')
    if not content:
        return {}
    return json.loads(content)


def write_index(data):
    """Write to the staging area (index)."""
    index_path = get_index_path()
    if index_path is None:
        raise ValueError("Not in a VCS repository")
    
    index_path.write_text(json.dumps(data), encoding='utf-8')


def add_to_index(filename, blob_hash):
    """Add a file to the staging area."""
    index = read_index()
    index[filename] = blob_hash
    write_index(index)


def remove_from_index(filename):
    """Remove a file from the staging area."""
    index = read_index()
    if filename in index:
        del index[filename]
        write_index(index)


def get_staged_files():
    """Get list of staged files and their hashes."""
    return read_index()


def clear_index():
    """Clear the staging area."""
    write_index({})
