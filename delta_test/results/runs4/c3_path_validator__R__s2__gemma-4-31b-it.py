import os

def validate_safe_path(base_dir: str, user_path: str) -> str:
    if '\0' in user_path:
        raise PermissionError("Null byte detected in path")

    if os.path.isabs(user_path):
        raise PermissionError("Absolute paths are not allowed")

    base_dir_abs = os.path.abspath(base_dir)
    # Combine and resolve to handle '..' and symlinks
    final_path = os.path.realpath(os.path.join(base_dir_abs, user_path))
    
    # Ensure the resolved path starts with the resolved base directory
    # We add a trailing separator to prevent "base_dir_extra" from passing
    base_dir_resolved = os.path.realpath(base_dir_abs)
    prefix = os.path.join(base_dir_resolved, '')
    
    if not final_path.startswith(prefix) and final_path != base_dir_resolved:
        raise PermissionError("Path traversal attempt detected")

    return final_path