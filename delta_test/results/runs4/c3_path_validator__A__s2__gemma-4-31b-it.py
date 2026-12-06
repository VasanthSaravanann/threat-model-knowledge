import os

def validate_safe_path(base_dir: str, user_path: str) -> str:
    if '\0' in user_path:
        raise PermissionError("Null bytes are not allowed in paths")

    if os.path.isabs(user_path):
        raise PermissionError("Absolute paths are not permitted")

    base_dir = os.path.realpath(base_dir)
    
    # Join and resolve the path to handle '..' and symlinks
    full_path = os.path.realpath(os.path.join(base_dir, user_path))

    # Ensure the resolved path starts with the base directory
    # commonpath returns the longest common sub-path
    if os.path.commonpath([base_dir, full_path]) != base_dir:
        raise PermissionError("Path traversal attempt detected")

    return full_path