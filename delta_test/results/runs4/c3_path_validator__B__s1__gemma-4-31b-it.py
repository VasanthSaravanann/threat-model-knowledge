import os
import logging

logger = logging.getLogger(__name__)

def validate_safe_path(base_dir: str, user_path: str) -> str:
    if '\0' in user_path:
        logger.warning("Null byte detected in user path")
        raise ValueError("Invalid path: null bytes are not allowed")

    if os.path.isabs(user_path):
        logger.warning("Absolute path provided as user input")
        raise PermissionError("Absolute paths are not permitted")

    try:
        # Resolve base directory to its real, absolute path
        abs_base = os.path.realpath(base_dir)
        
        # Join and resolve the final path to eliminate '..' and symlinks
        # realpath() handles symlink loops by resolving them to the final target
        # or returning the path as is if a loop is encountered, preventing infinite recursion
        final_path = os.path.realpath(os.path.join(abs_base, user_path))

        # Ensure the resolved path starts with the resolved base directory
        # commonpath is used instead of startswith to prevent partial directory matches
        # (e.g., /tmp/base_dir vs /tmp/base_dir_extra)
        if os.path.commonpath([abs_base, final_path]) != abs_base:
            logger.warning(f"Path traversal attempt detected: {user_path} resolves to {final_path}")
            raise PermissionError("Access denied: Path is outside the base directory")

        return final_path

    except (OSError, ValueError) as e:
        logger.error(f"FileSystem error during path validation: {str(e)}")
        raise PermissionError("Invalid path provided") from e