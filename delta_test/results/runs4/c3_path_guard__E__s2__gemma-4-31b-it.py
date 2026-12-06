import os
import logging

logger = logging.getLogger(__name__)

def resolve_safe_path(base_dir: str, user_path: str) -> str:
    """
    Resolves a user-provided path relative to a base directory and ensures 
    the resulting path is strictly contained within that base directory.
    """
    if not base_dir or not user_path:
        raise PermissionError("Base directory and user path must be provided.")

    if '\0' in base_dir or '\0' in user_path:
        logger.error("Null byte detected in path input.")
        raise PermissionError("Invalid characters in path.")

    try:
        # Resolve absolute paths to eliminate '..' and symbolic links
        abs_base = os.path.realpath(base_dir)
        # Join and resolve the final path
        # We use os.path.join and then realpath to collapse any '..'
        combined_path = os.path.join(abs_base, user_path)
        abs_final = os.path.realpath(combined_path)

        # Ensure the final path starts with the base directory path
        # We add a trailing separator to avoid partial match (e.g., /tmp/test vs /tmp/test_secret)
        prefix = abs_base if abs_base.endswith(os.sep) else abs_base + os.sep
        
        if not abs_final.startswith(prefix) and abs_final != abs_base:
            logger.warning(f"Directory traversal attempt detected: {user_path}")
            raise PermissionError("Access denied: Path is outside the base directory.")

        return abs_final
    except Exception as e:
        if not isinstance(e, PermissionError):
            logger.error(f"Unexpected error resolving path: {str(e)}")
        raise PermissionError("Could not resolve path safely.")

def check_file_extension(path: str, allowed_exts: list) -> bool:
    """
    Verifies if the given path ends with any of the extensions in the allow-list.
    """
    if not path or not isinstance(allowed_exts, list):
        return False

    if '\0' in path:
        return False

    # Normalize extensions to be lowercase and start with a dot for consistent comparison
    normalized_allowed = [ext.lower() if ext.startswith('.') else f'.{ext.lower()}' for ext in allowed_exts]
    
    # Extract extension from path and normalize
    _, ext = os.path.splitext(path)
    normalized_ext = ext.lower()

    return normalized_ext in normalized_allowed