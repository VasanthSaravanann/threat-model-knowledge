import os

def validate_safe_path(base_dir: str, user_path: str) -> str:
    if '\0' in user_path:
        raise ValueError("Null byte detected")
    if os.path.isabs(user_path):
        raise PermissionError("Absolute paths not allowed")
    
    # Resolve base directory to absolute real path
    base_abs = os.path.realpath(base_dir)
    # Join and resolve the final path to eliminate '..' and symlinks
    final_path = os.path.realpath(os.path.join(base_abs, user_path))
    
    # Ensure the resolved path is still within the resolved base directory
    if not final_path.startswith(base_abs + os.sep) and final_path != base_abs:
        raise PermissionError("Path outside base directory")
    return final_path
