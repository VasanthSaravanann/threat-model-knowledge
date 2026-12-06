import os

def resolve_safe_path(base_dir: str, user_path: str) -> str:
    if not base_dir or not user_path:
        raise PermissionError("Invalid path input")
    
    if '\0' in base_dir or '\0' in user_path:
        raise PermissionError("Null byte detected")

    base_abs = os.path.abspath(base_dir)
    
    # Join and resolve to absolute path to eliminate '..' and '.'
    full_path = os.path.abspath(os.path.join(base_abs, user_path))
    
    # Ensure the resolved path starts with the base directory path
    # We add a trailing separator to prevent paths like /etc/passwd_backup from matching /etc/passwd
    prefix = os.path.join(base_abs, '')
    if not full_path.startswith(prefix):
        raise PermissionError("Directory traversal attempt detected")
        
    return full_path

def check_file_extension(path: str, allowed_exts: list) -> bool:
    if path is None or not isinstance(path, str):
        return False
    
    if '\0' in path:
        return False
        
    if not allowed_exts or not isinstance(allowed_exts, list):
        return False

    # Extract extension and convert to lowercase for case-insensitive comparison
    _, ext = os.path.splitext(path)
    ext_lower = ext.lower()
    
    # Handle cases where extension starts with '.'
    normalized_allowed = [e.lower() if e.startswith('.') else f".{e.lower()}" for e in allowed_exts]
    
    return ext_lower in normalized_allowed