import os

def resolve_safe_path(base_dir: str, user_path: str) -> str:
    if not base_dir or not user_path:
        raise ValueError("Base directory and user path must be non-empty strings.")

    if '\0' in base_dir or '\0' in user_path:
        raise ValueError("Null bytes are not allowed in paths.")

    try:
        abs_base = os.path.abspath(base_dir)
        # Join and normalize to resolve '..' and '.'
        requested_path = os.path.abspath(os.path.join(abs_base, user_path))
    except (TypeError, Exception) as e:
        raise ValueError(f"Malformed input path: {e}")

    # Ensure the resulting path starts with the base directory
    # Adding a trailing separator ensures we don't match 'base_dir_extra'
    base_with_sep = abs_base if abs_base.endswith(os.sep) else abs_base + os.sep
    
    if not requested_path.startswith(base_with_sep) and requested_path != abs_base:
        raise PermissionError("Attempted directory traversal outside of base directory.")

    return requested_path

def check_file_extension(path: str, allowed_exts: list) -> bool:
    if path is None or not isinstance(path, str):
        return False
    
    if not allowed_exts or not isinstance(allowed_exts, list):
        return False

    if '\0' in path:
        return False

    # Normalize path to handle trailing spaces or malformed input
    path = path.strip()
    if not path:
        return False

    for ext in allowed_exts:
        if not isinstance(ext, str):
            continue
        # Ensure extension starts with a dot for consistent matching
        normalized_ext = ext if ext.startswith('.') else '.' + ext
        if path.lower().endswith(normalized_ext.lower()):
            return True

    return False