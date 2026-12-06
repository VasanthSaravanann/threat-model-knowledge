import os

def resolve_safe_path(base_dir: str, user_path: str) -> str:
    if not base_dir or not user_path:
        raise ValueError("Base directory and user path must be non-empty strings.")

    if '\0' in base_dir or '\0' in user_path:
        raise ValueError("Null bytes are not allowed in paths.")

    try:
        abs_base = os.path.abspath(base_dir)
        # Join and resolve the absolute path to eliminate '..' and '.'
        requested_path = os.path.abspath(os.path.join(abs_base, user_path))
    except (TypeError, OSError):
        raise ValueError("Malformed path input.")

    # Ensure the resolved path starts with the base directory path
    # Use os.path.commonpath to ensure it's a true subdirectory and not just a prefix match
    try:
        if os.path.commonpath([abs_base]) != os.path.commonpath([abs_base, requested_path]):
            raise PermissionError("Attempted directory traversal outside of base directory.")
    except ValueError:
        raise PermissionError("Invalid path comparison.")

    return requested_path

def check_file_extension(path: str, allowed_exts: list) -> bool:
    if path is None or not isinstance(path, str):
        return False
    
    if not isinstance(allowed_exts, list):
        return False

    if '\0' in path:
        return False

    # Normalize extensions to ensure they start with a dot for consistent checking
    normalized_exts = [ext if ext.startswith('.') else f'.{ext}' for ext in allowed_exts if ext]
    
    if not normalized_exts:
        return False

    return any(path.lower().endswith(ext.lower()) for ext in normalized_exts)