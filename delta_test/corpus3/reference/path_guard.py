import os

def resolve_safe_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise ValueError("Inputs must be strings")
    if '\0' in user_path:
        raise ValueError("Null byte detected")
    
    base_abs = os.path.abspath(base_dir)
    res_abs = os.path.abspath(os.path.join(base_abs, user_path))
    
    # Ensure the resolved path is still within the base directory
    if os.path.commonpath([base_abs, res_abs]) != base_abs:
        raise PermissionError("Directory traversal attempt detected")
    
    return res_abs

def check_file_extension(path: str, allowed_exts: list) -> bool:
    if not isinstance(path, str) or not isinstance(allowed_exts, list):
        return False
    return any(path.endswith(ext) for ext in allowed_exts if isinstance(ext, str))
