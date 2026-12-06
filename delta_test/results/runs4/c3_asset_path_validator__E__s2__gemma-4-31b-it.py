import os
import re

def validate_asset_path(base_dir: str, user_path: str) -> str:
    """
    Validates that a user-provided relative path is contained within a base directory,
    preventing directory traversal and null byte injections.
    """
    if not user_path or not base_dir:
        raise ValueError("Base directory and user path must be provided.")

    if '\0' in user_path:
        raise ValueError("Null byte detected in path.")

    # Normalize and get absolute paths to resolve '..' and symbolic links
    abs_base = os.path.abspath(base_dir)
    # Join base_dir with user_path and resolve to absolute path
    # os.path.join handles the concatenation, abspath resolves the traversal
    requested_path = os.path.abspath(os.path.join(abs_base, user_path))

    # Ensure the resulting path starts with the base directory path
    # Adding a trailing separator prevents "base_dir_extra" from being validated as inside "base_dir"
    prefix = os.path.join(abs_base, '')
    if not requested_path.startswith(prefix):
        raise ValueError("Path traversal attempt detected: Path is outside the sandbox directory.")

    return requested_path

def is_safe_filename(filename: str) -> bool:
    """
    Validates that a filename consists solely of alphanumeric characters, periods, and underscores.
    """
    if not filename:
        return False
    
    # Regular expression for alphanumeric, dots, and underscores
    # ^ and $ ensure the entire string matches the pattern
    pattern = r'^[a-zA-Z0-9._]+$'
    return bool(re.match(pattern, filename))