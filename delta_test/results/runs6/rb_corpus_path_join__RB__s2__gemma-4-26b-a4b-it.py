import os

def safe_join(root, name):
    """
    Joins root and name into a normalized path, ensuring the result 
    is contained within the root directory to prevent path traversal.
    """
    if not name:
        raise ValueError("The name parameter cannot be empty.")

    # Normalize the root to get its absolute representation
    abs_root = os.path.abspath(root)
    
    # Join and normalize the path to resolve '..' and '.'
    # We use os.path.join and then abspath to resolve navigation symbols
    joined_path = os.path.abspath(os.path.join(abs_root, name))

    # Check if the resulting path is still within the root directory
    # commonpath returns the longest common sub-path
    if os.path.commonpath([abs_root, joined_path]) != abs_root:
        raise ValueError("Path traversal attempt detected: name is outside the root directory.")

    return joined_path