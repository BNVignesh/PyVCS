import os
import hashlib
import json
from pathlib import Path
from datetime import datetime
from vcs.repo import get_vcs_path


def hash_content(content):
    """Hash content using SHA-1."""
    if isinstance(content, str):
        content = content.encode('utf-8')
    return hashlib.sha1(content).hexdigest()


def get_objects_path():
    """Get path to objects directory."""
    vcs_path = get_vcs_path()
    if vcs_path is None:
        return None
    return vcs_path / "objects"


def store_object(data, obj_type="blob"):
    """Store an object and return its hash."""
    objects_path = get_objects_path()
    if objects_path is None:
        raise ValueError("Not in a VCS repository")
    
    content = json.dumps(data, ensure_ascii=False)
    obj_hash = hash_content(content)
    
    folder = objects_path / obj_hash[:2]
    folder.mkdir(parents=True, exist_ok=True)
    
    obj_path = folder / obj_hash[2:]
    if not obj_path.exists():
        obj_path.write_text(content, encoding='utf-8')
    
    return obj_hash


def get_object(obj_hash):
    """Retrieve an object by its hash."""
    objects_path = get_objects_path()
    if objects_path is None:
        raise ValueError("Not in a VCS repository")
    
    if len(obj_hash) < 2:
        return None
    
    obj_path = objects_path / obj_hash[:2] / obj_hash[2:]
    if not obj_path.exists():
        return None
    
    content = obj_path.read_text(encoding='utf-8')
    return json.loads(content)


class Blob:
    """Represents file content."""
    
    def __init__(self, content):
        self.content = content
        if isinstance(content, bytes):
            import base64
            self.data = {"type": "blob", "content": base64.b64encode(content).decode('utf-8'), "encoding": "base64"}
        else:
            self.data = {"type": "blob", "content": content}
    
    def hash(self):
        """Return the hash of this blob."""
        return store_object(self.data)
    
    @classmethod
    def from_file(cls, file_path):
        """Create a blob from a file."""
        content = Path(file_path).read_bytes()
        return cls(content)
    
    @classmethod
    def from_hash(cls, obj_hash):
        """Retrieve a blob from its hash."""
        data = get_object(obj_hash)
        if data and data.get("type") == "blob":
            encoding = data.get("encoding")
            if encoding == "base64":
                import base64
                content = base64.b64decode(data["content"])
            else:
                content = data["content"].encode('utf-8')
            return cls(content)
        return None
    
    def get_content(self):
        """Get the blob content."""
        return self.content


class Commit:
    """Represents a commit (snapshot)."""
    
    def __init__(self, tree_hash, message, parent=None, author=None):
        self.tree_hash = tree_hash
        self.message = message
        self.parent = parent
        self.author = author or "user"
        self.timestamp = datetime.now().isoformat()
        
        self.data = {
            "type": "commit",
            "tree": tree_hash,
            "message": message,
            "parent": parent,
            "author": self.author,
            "timestamp": self.timestamp
        }
    
    def hash(self):
        """Return the hash of this commit."""
        return store_object(self.data)
    
    @classmethod
    def from_hash(cls, obj_hash):
        """Retrieve a commit from its hash."""
        data = get_object(obj_hash)
        if data and data.get("type") == "commit":
            return cls(
                tree_hash=data["tree"],
                message=data["message"],
                parent=data.get("parent"),
                author=data.get("author")
            )
        return None
    
    def get_tree(self):
        """Get the tree hash of this commit."""
        return self.tree_hash
    
    def get_parent(self):
        """Get the parent commit hash."""
        return self.parent
    
    def get_message(self):
        """Get the commit message."""
        return self.message
    
    def get_timestamp(self):
        """Get the commit timestamp."""
        return self.timestamp
    
    def get_author(self):
        """Get the commit author."""
        return self.author


class Tree:
    """Represents a directory structure (mapping filenames to blob hashes)."""
    
    def __init__(self, entries=None):
        self.entries = entries or {}
        self.data = {"type": "tree", "entries": self.entries}
    
    def hash(self):
        """Return the hash of this tree."""
        return store_object(self.data)
    
    @classmethod
    def from_hash(cls, obj_hash):
        """Retrieve a tree from its hash."""
        data = get_object(obj_hash)
        if data and data.get("type") == "tree":
            return cls(data.get("entries", {}))
        return None
    
    def get_entries(self):
        """Get all entries (filename -> blob hash)."""
        return self.entries
    
    def add_entry(self, filename, blob_hash):
        """Add a file entry."""
        self.entries[filename] = blob_hash
        self.data["entries"] = self.entries
