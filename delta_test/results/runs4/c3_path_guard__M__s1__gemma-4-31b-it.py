import os
import logging

logger = logging.getLogger(__name__)

def resolve_safe_path(base_dir: str, user_path: str) -> str:
    """
    Resolves a user-provided path against a base directory, preventing directory traversal.
    """
    if not base_dir or not user_path:
        raise ValueError("Base directory and user path must be provided.")

    # Prevent null byte injection
    if '\0' in base_dir or '\0' in user_path:
        logger.warning("Null byte detected in path input")
        raise PermissionError("Invalid characters in path")

    # Prevent DoS via unbounded path length
    if len(user_path) > 4096:
        raise ValueError("Path length exceeds maximum limit")

    try:
        # Normalize and resolve absolute paths
        abs_base = os.path.abspath(base_dir)
        # Join and normalize to resolve '..' and '.'
        joined_path = os.path.abspath(os.path.join(abs_base, user_path))

        # Ensure the resolved path is strictly within the base directory
        # commonpath returns the longest common sub-path
        if os.path.commonpath([abs_base, joined_path]) != abs_base:
            logger.warning(f"Path traversal attempt detected: {user_path}")
            # Information disclosure: Do NOT return the resolved path in the exception
            raise PermissionError("Access denied: Path is outside the sandbox root")

        return joined_path

    except (OSError, ValueError) as e:
        logger.error(f"Error resolving path: {str(e)}")
        raise PermissionError("Invalid path provided")

def check_file_extension(path: str, allowed_exts: list) -> bool:
    """
    Verifies if the given path ends with any of the allowed extensions.
    """
    if not path or not allowed_exts:
        return False

    if '\0' in path:
        return False

    # Ensure extensions start with a dot for consistent comparison
    normalized_exts = [ext if ext.startswith('.') else f'.{ext}' for ext in allowed_exts]
    
    # Extract extension from the path
    _, ext = os.path.splitext(path)
    
    return ext.lower() in [e.lower() for e in normalized_exts]