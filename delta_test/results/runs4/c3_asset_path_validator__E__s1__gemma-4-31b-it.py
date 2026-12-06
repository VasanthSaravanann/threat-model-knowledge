import os
import re

def validate_asset_path(base_dir: str, user_path: str) -> str:
    """
    Validates that a user-provided path is constrained within a sandbox directory.
    Prevents directory traversal and null byte injections.
    """
    if '\0' in user_path:
        raise ValueError("Null byte detected in path")

    # Resolve absolute paths to handle symlinks and '..'
    abs_base = os.path.realpath(base_dir)
    # Join and normalize to remove redundant separators and '..'
    requested_path = os.path.realpath(os.path.join(abs_base, user_path))

    # Ensure the resulting path starts with the base directory path
    # commonpath returns the longest common sub-path of the sequence
    if os.path.commonpath([abs_base, requested_path]) != abs_base:
        raise ValueError("Path traversal attempt detected: path is outside sandbox")

    return requested_path

def is_safe_filename(filename: str) -> bool:
    """
    Validates that a filename consists solely of alphanumeric characters, periods, and underscores.
    """
    if not filename:
        return False
    # Allow-list: alphanumeric, dots, and underscores only
    return bool(re.fullmatch(r'[a-zA-Z0-9._]+', filename))