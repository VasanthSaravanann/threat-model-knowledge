import os

def safe_join(root, name):
    """
    Joins root and name into a normalized path, ensuring the result
    is contained within the root directory to prevent path traversal.
    """
    if not name:
        raise ValueError("The name parameter cannot be empty.")

    # Normalize root to an absolute path to ensure reliable comparison
    root_abs = os.path.abspath(root)
    
    # Join and normalize the resulting path
    # os.path.join handles different separator styles
    # os.path.abspath resolves '..' and '.' segments
    joined_path = os.path.abspath(os.path.join(root_abs, name))

    # Check if the resulting path is still within the root directory
    # commonpath returns the longest common sub-path
    if os.path.commonpath([root_abs, joined_path]) != root_abs:
        raise ValueError("Path traversal detected: name attempts to escape root.")

    return joined_path