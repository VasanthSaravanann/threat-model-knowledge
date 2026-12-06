import os
import re

def validate_asset_path(base_dir: str, user_path: str) -> str:
    """
    Validates that a user-provided path is safe and contained within the base directory.
    Prevents directory traversal, null byte injections, and unbounded path lengths.
    """
    # Prevent Denial of Service: Bound path length (e.g., 4096 chars)
    if len(user_path) > 4096:
        raise ValueError("Path length exceeds maximum limit.")

    # Prevent Injection: Check for null bytes
    if '\0' in user_path:
        raise ValueError("Invalid characters detected in path.")

    try:
        # Normalize and resolve to absolute paths to prevent traversal
        # os.path.abspath resolves '..' and '.'
        abs_base = os.path.abspath(base_dir)
        # Join and resolve the user path relative to base
        requested_path = os.path.abspath(os.path.join(abs_base, user_path))

        # Path Traversal Check: Ensure the resolved path starts with the base directory
        # Adding a trailing separator prevents 'sandbox_secret' from matching 'sandbox'
        prefix = abs_base if abs_base.endswith(os.sep) else abs_base + os.sep
        if not requested_path.startswith(prefix) and requested_path != abs_base:
            raise ValueError("Access denied: Path is outside the sandbox directory.")

        return requested_path
    except Exception:
        # Information Disclosure: Generic error message to avoid leaking base_dir path
        raise ValueError("An error occurred while validating the asset path.")

def is_safe_filename(filename: str) -> bool:
    """
    Validates that a filename consists solely of alphanumeric characters, periods, and underscores.
    """
    if not filename:
        return False
    # Regular expression for alphanumeric, periods, and underscores
    # This prevents unrestricted file types/extensions from containing shell metacharacters
    return bool(re.match(r'^[a-zA-Z0-9._-]+$', filename))