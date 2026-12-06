import os

def resolve_safe_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise TypeError("Arguments must be strings")

    if '\0' in base_dir or '\0' in user_path:
        raise PermissionError("Null byte detected in path")

    abs_base = os.path.abspath(base_dir)
    
    # Join and resolve the path to remove '..' and '.'
    # Using os.path.join and os.path.abspath handles normalization
    joined_path = os.path.abspath(os.path.join(abs_base, user_path))

    # Ensure the resolved path starts with the base directory path
    # commonpath is used to avoid partial match attacks (e.g., /home/user vs /home/username)
    if os.path.commonpath([abs_base, joined_path]) != abs_base:
        raise PermissionError("Attempted directory traversal outside base directory")

    return joined_path

def check_file_extension(path: str, allowed_exts: list) -> bool:
    if not isinstance(path, str) or not isinstance(allowed_exts, list):
        return False

    if '\0' in path:
        return False

    if not path:
        return False

    # Get the extension and convert to lowercase for case-insensitive comparison
    _, ext = os.path.splitext(path)
    ext_lower = ext.lower()

    # Ensure the extension starts with a dot if provided in the list without one, 
    # or handle it consistently. The spec says "ends with any of the extensions".
    # We check if the lower-case extension matches any lower-case entry in the allow-list.
    for allowed in allowed_exts:
        if not isinstance(allowed, str):
            continue
        if ext_lower == allowed.lower():
            return True

    return False