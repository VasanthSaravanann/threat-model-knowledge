import os

def safe_join(root, name):
    """
    Joins root and name into a path, preventing path traversal attacks.
    Ensures the resulting path is contained within the root directory.
    """
    if not name:
        raise ValueError("The name parameter cannot be empty.")

    # Normalize root to get a consistent base for comparison
    root_abs = os.path.abspath(root)
    
    # Join and normalize the path to resolve '..' and '.'
    joined_path = os.path.abspath(os.path.join(root_abs, name))

    # Ensure the resolved path starts with the absolute root path
    # commonpath is used to avoid partial string matches (e.g., /data vs /data_secret)
    if os.path.commonpath([root_abs]) != os.path.commonpath([root_abs, joined_path]):
        raise ValueError("Path traversal detected: name must be contained within root.")

    return joined_path