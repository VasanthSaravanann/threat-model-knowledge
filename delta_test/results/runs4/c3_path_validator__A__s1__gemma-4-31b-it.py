import os

def validate_safe_path(base_dir: str, user_path: str) -> str:
    if '\0' in user_path:
        raise PermissionError("Null byte detected in path")
    
    if os.path.isabs(user_path):
        raise PermissionError("Absolute paths are not permitted")

    # Resolve base_dir to its real absolute path
    base_dir = os.path.realpath(base_dir)
    
    # Join and resolve the final path to handle '..' and symlinks
    final_path = os.path.realpath(os.path.join(base_dir, user_path))

    # Ensure the resolved path starts with the resolved base directory
    # commonpath is used to avoid partial string matches (e.g., /tmp/dir vs /tmp/directory)
    if os.path.commonpath([base_dir]) != os.path.commonpath([base_dir, final_path]):
        raise PermissionError("Path traversal detected: path is outside the base directory")

    return final_path