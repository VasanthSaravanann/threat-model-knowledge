import os
import logging

logger = logging.getLogger(__name__)

def resolve_safe_path(base_dir: str, user_path: str) -> str:
    """
    Sanitizes user-provided paths to prevent directory traversal.
    """
    if not base_dir or not user_path:
        raise ValueError("Base directory and user path must be non-empty.")

    # Mitigation: Null byte injection
    if '\0' in base_dir or '\0' in user_path:
        logger.warning("Null byte detected in path input.")
        raise PermissionError("Invalid characters in path.")

    # Mitigation: Denial of Service (unbounded path length)
    # Max path length for most systems is 4096
    if len(user_path) > 4096:
        logger.warning("Path length exceeds safety limit.")
        raise ValueError("Path is too long.")

    try:
        # Resolve absolute paths and normalize
        abs_base = os.path.abspath(base_dir)
        # Join and then resolve to eliminate '..' and '.'
        requested_path = os.path.abspath(os.path.join(abs_base, user_path))

        # Mitigation: Path traversal
        # Ensure the resolved path starts with the base directory
        # commonpath returns the longest common sub-path
        if os.path.commonpath([abs_base, requested_path]) != abs_base:
            logger.warning(f"Traversal attempt detected: {user_path}")
            # Mitigation: Information disclosure (do not return requested_path in error)
            raise PermissionError("Access denied: Path is outside the sandbox.")

        return requested_path

    except (OSError, ValueError) as e:
        logger.error(f"Path resolution error: {str(e)}")
        raise PermissionError("An error occurred while resolving the path.")

def check_file_extension(path: str, allowed_exts: list) -> bool:
    """
    Verifies if the path ends with an allowed extension.
    """
    if not path or not isinstance(allowed_exts, list):
        return False

    # Mitigation: Null byte injection
    if '\0' in path:
        logger.warning("Null byte detected in filename.")
        return False

    # Ensure extensions start with a dot for consistent comparison
    normalized_exts = [ext if ext.startswith('.') else f'.{ext}' for ext in allowed_exts]
    
    return any(path.lower().endswith(ext.lower()) for ext in normalized_exts)