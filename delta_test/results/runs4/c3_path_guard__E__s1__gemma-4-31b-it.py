import os

def resolve_safe_path(base_dir: str, user_path: str) -> str:
    """
    Resolves a user-provided path relative to a base directory, 
    preventing directory traversal attacks.
    """
    if not base_dir or not user_path:
        raise PermissionError("Base directory and user path must be provided.")

    # Prevent null byte injection
    if '\0' in base_dir or '\0' in user_path:
        raise PermissionError("Null bytes detected in path input.")

    # Resolve absolute paths to eliminate symlinks and '..'
    abs_base = os.path.abspath(base_dir)
    
    # Join and resolve the final path
    # We use os.path.join then abspath to normalize the result
    requested_path = os.path.abspath(os.path.join(abs_base, user_path))

    # Ensure the resolved path starts with the base directory
    # commonpath is used to ensure we are not fooled by paths like /tmp/base_dir_extra
    if os.path.commonpath([abs_base, requested_path]) != abs_base:
        raise PermissionError("Attempted directory traversal detected.")

    return requested_path

def check_file_extension(path: str, allowed_exts: list) -> bool:
    """
    Verifies if the given path ends with any of the allowed extensions.
    """
    if not path or not isinstance(allowed_exts, list):
        return False

    # Prevent null byte injection
    if '\0' in path:
        return False

    # Normalize extensions to be lowercase and start with a dot
    normalized_allowed = [ext.lower() if ext.startswith('.') else f".{ext.lower()}" for ext in allowed_exts]
    
    # Get the extension of the provided path
    _, ext = os.path.splitext(path)
    ext = ext.lower()

    return ext in normalized_allowed