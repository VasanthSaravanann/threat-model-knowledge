import os

def validate_safe_path(base_dir: str, user_path: str) -> str:
    if '\0' in user_path:
        raise PermissionError("Null bytes are not allowed in paths")
    
    if os.path.isabs(user_path):
        raise PermissionError("Absolute paths are not allowed")

    base_abs = os.path.realpath(base_dir)
    # Join and resolve the path to handle '..' and symlinks
    final_path = os.path.realpath(os.path.join(base_abs, user_path))

    # Ensure the resolved path starts with the base directory path
    # Use commonpath to avoid partial string matches (e.g., /tmp/base and /tmp/base_extra)
    if os.path.commonpath([base_abs]) != os.path.commonpath([base_abs, final_path]):
        raise PermissionError("Path traversal detected: path is outside the base directory")

    return final_path