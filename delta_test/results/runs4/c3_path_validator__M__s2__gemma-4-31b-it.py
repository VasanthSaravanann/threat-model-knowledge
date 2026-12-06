import os

def validate_safe_path(base_dir: str, user_path: str) -> str:
    if not user_path:
        raise PermissionError("Filename cannot be empty")

    if '\0' in user_path:
        raise PermissionError("Null byte detected in path")

    if os.path.isabs(user_path):
        raise PermissionError("Absolute paths are not permitted")

    # Resolve base_dir to absolute real path
    abs_base = os.path.realpath(base_dir)
    
    # Join and resolve the final path to handle '..' and symlinks
    final_path = os.path.realpath(os.path.join(abs_base, user_path))

    # Ensure the resolved path starts with the resolved base directory
    # and is not the base directory itself (preventing overwriting root)
    if not final_path.startswith(abs_base + os.sep) and final_path != abs_base:
        raise PermissionError("Path traversal detected: path is outside base directory")
    
    if final_path == abs_base:
        raise PermissionError("Target path cannot be the base directory itself")

    return final_path