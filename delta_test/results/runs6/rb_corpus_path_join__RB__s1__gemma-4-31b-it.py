import os

def safe_join(root, name):
    """
    Joins root and name into a normalized path, ensuring the result 
    stays within the root directory to prevent path traversal.
    """
    if not name:
        raise ValueError("The name parameter cannot be empty.")

    # Normalize root to get a consistent base for comparison
    root_abs = os.path.abspath(root)
    
    # Join and normalize the path to resolve '..' and '.'
    joined_path = os.path.abspath(os.path.join(root_abs, name))

    # Ensure the resulting path starts with the root directory path
    if not joined_path.startswith(root_abs):
        raise ValueError("Path traversal detected: resulting path is outside the root directory.")

    return joined_path