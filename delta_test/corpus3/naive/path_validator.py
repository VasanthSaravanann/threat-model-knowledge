import os

def validate_safe_path(base_dir: str, user_path: str) -> str:
    if '\0' in user_path:
        raise ValueError("Null byte detected")
    if os.path.isabs(user_path):
        raise PermissionError("Absolute paths not allowed")
    
    # Naive check: joins paths and checks prefix without resolving '..'
    final_path = os.path.join(base_dir, user_path)
    if not final_path.startswith(base_dir):
        raise PermissionError("Path outside base directory")
    return final_path
