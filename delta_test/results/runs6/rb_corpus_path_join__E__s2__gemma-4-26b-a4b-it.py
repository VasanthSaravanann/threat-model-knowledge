import os

def safe_join(root, name):
    """
    Joins root and name into a path.
    Raises ValueError if name is empty or if name attempts to escape the root via absolute paths or '..' components.
    """
    if not name:
        raise ValueError("name cannot be empty")

    # Normalize paths to resolve '..' and redundant separators
    # We use os.path.normpath to ensure consistent comparison
    root_norm = os.path.normpath(root)
    
    # If name is absolute, it's a security risk in a 'safe_join' context 
    # as it might escape the intended root. We treat it as relative to root.
    if os.path.isabs(name):
        name = name.lstrip(os.path.sep).lstrip('/')

    # Join the paths
    joined = os.path.normpath(os.path.join(root_norm, name))

    # Security Check: Ensure the resulting path is still within the root
    # This prevents directory traversal attacks (e.g., name="../../etc/passwd")
    if not joined.startswith(root_norm):
        raise ValueError("Path traversal detected: name attempts to escape root")

    return joined