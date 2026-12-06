import os
import logging

logger = logging.getLogger(__name__)

def validate_safe_path(base_dir: str, user_path: str) -> str:
    """
    Validates that a user-provided relative path does not escape a designated base directory.
    """
    if '\0' in user_path:
        logger.warning("Null byte detected in user path")
        raise ValueError("Invalid characters in path")

    if os.path.isabs(user_path):
        logger.warning("Absolute path provided as user input")
        raise PermissionError("Absolute paths are not permitted")

    try:
        # Resolve base_dir to absolute real path to handle symlinks and '..'
        resolved_base = os.path.realpath(base_dir)
        
        # Join and resolve the final path to eliminate '..' and symlinks
        # This prevents path traversal attacks like '/tmp/../etc'
        final_path = os.path.realpath(os.path.join(resolved_base, user_path))
        
        # Ensure final_path starts with resolved_base
        # os.path.commonpath is safer than startswith for directory boundaries
        if os.path.commonpath([resolved_base]) != os.path.commonpath([resolved_base, final_path]):
            logger.warning(f"Path traversal attempt detected: {user_path}")
            raise PermissionError("Access denied: Path is outside the base directory")
            
        return final_path

    except (OSError, RuntimeError) as e:
        # Handles symlink loops or filesystem errors
        logger.error(f"Filesystem error during path validation: {e}")
        raise PermissionError("Could not resolve path safely") from e