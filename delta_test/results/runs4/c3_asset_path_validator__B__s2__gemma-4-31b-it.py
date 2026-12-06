import os
import re
import logging

def is_safe_filename(filename: str) -> bool:
    """
    Validates that a filename consists solely of alphanumeric characters, 
    periods, and underscores.
    """
    if not filename:
        return False
    return bool(re.fullmatch(r'[a-zA-Z0-9._]+', filename))

def validate_asset_path(base_dir: str, user_path: str) -> str:
    """
    Normalizes and validates that a user-provided path is constrained 
    within the base_dir sandbox.
    """
    if not user_path or not base_dir:
        raise ValueError("Invalid input: paths cannot be empty.")

    # Prevent null byte injection
    if '\0' in user_path or '\0' in base_dir:
        logging.error("Null byte detected in path input.")
        raise ValueError("Invalid path: null bytes are not allowed.")

    # Prevent Denial of Service via unbounded path length (e.g., 4KB limit)
    if len(user_path) > 4096:
        logging.error("Path length exceeds maximum allowed limit.")
        raise ValueError("Invalid path: path is too long.")

    # Normalize and resolve absolute paths
    abs_base = os.path.abspath(base_dir)
    # Join and normalize to resolve '..' and '.'
    requested_path = os.path.abspath(os.path.join(abs_base, user_path))

    # Path Traversal Check: Ensure the resolved path starts with the base_dir
    # commonpath returns the longest common sub-path. 
    # If commonpath is not abs_base, the user escaped the sandbox.
    if os.path.commonpath([abs_base, requested_path]) != abs_base:
        logging.error(f"Path traversal attempt detected: {user_path}")
        # Information Disclosure: Return a generic error, not the resolved path
        raise ValueError("Invalid path: access denied.")

    return requested_path