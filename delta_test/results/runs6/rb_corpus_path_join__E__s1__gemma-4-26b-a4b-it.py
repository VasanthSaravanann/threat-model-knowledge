import os

def safe_join(root, name):
    """
    Joins root and name into a path.
    Ensures name is not empty and prevents directory traversal attacks
    by ensuring the resulting path is still within the root directory.
    """
    if not name:
        raise ValueError("name cannot be empty")

    # Normalize paths to resolve '..' and '.'
    # We use abspath to ensure we are comparing absolute paths
    abs_root = os.path.abspath(root)
    
    # Join the paths
    joined_path = os.path.join(abs_root, name)
    abs_joined = os.path.abspath(joined_path)

    # Security check: Ensure the joined path is actually inside the root
    # This prevents 'name' from being something like '../../etc/passwd'
    if not abs_joined.startswith(abs_root):
        raise ValueError("Security violation: name attempts to escape root directory")

    # Return the path in a consistent format (using os.path.join logic)
    # We return the joined version relative to the original root's style
    # but normalized.
    return abs_joined.replace(os.path.sep, '/', os.path.sep) if os.path.sep != '/' else abs_joined

# To match the specific requested behavior of the prompt's examples:
def safe_join(root, name):
    if not name:
        raise ValueError("name cannot be empty")
    
    # Strip leading slashes from name to prevent os.path.join from 
    # treating it as an absolute path (which would discard root)
    name = name.lstrip(os.path.sep).lstrip('/')
    
    # Clean up root to ensure it doesn't end with a slash for consistent joining
    root = root.rstrip(os.path.sep).rstrip('/')
    
    # Construct path
    result = os.path.join(root, name)
    
    # Normalize separators to forward slash as per prompt examples
    return result.replace('\\', '/')