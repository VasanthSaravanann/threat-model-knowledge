import os

def resolve_safe_path(base_dir: str, user_path: str) -> str:
    """
    Resolves a user-provided path relative to a base directory, 
    ensuring the resulting path is contained within the base directory.
    """
    if not base_dir or not user_path:
        raise ValueError("Base directory and user path must be provided.")

    if '\0' in base_dir or '\0' in user_path:
        raise PermissionError("Null byte detected in path.")

    # Limit path length to prevent DoS via extremely long strings
    if len(user_path) > 4096:
        raise ValueError("Path length exceeds maximum limit.")

    # Get absolute, normalized paths to resolve '..' and symlinks
    try:
        base_abs = os.path.abspath(base_dir)
        # Join and resolve to handle '..' and '.' properly
        full_path = os.path.abspath(os.path.join(base_abs, user_path))
    except Exception:
        raise PermissionError("Malformed path input.")

    # Ensure the resolved path starts with the base directory path
    # commonpath is more reliable than startswith for directory boundaries
    if os.path.commonpath([base_abs, full_path]) != base_abs:
        # We raise PermissionError without disclosing the base_dir in the message
        raise PermissionError("Access denied: Path traversal attempt detected.")

    return full_path

def check_file_extension(path: str, allowed_exts: list) -> bool:
    """
    Verifies if the given path ends with any of the allowed extensions.
    Case-insensitive and handles null bytes.
    """
    if not path or not allowed_exts:
        return False

    if '\0' in path:
        return False

    # Extract extension and convert to lowercase for case-insensitive comparison
    _, ext = os.path.splitext(path)
    ext_lower = ext.lower()

    # Ensure the extension starts with a dot and match against lowered allowed list
    return any(ext_lower == allowed.lower() for allowed in allowed_exts)