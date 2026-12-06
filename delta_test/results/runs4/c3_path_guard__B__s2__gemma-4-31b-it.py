import os
import logging

# Setup basic logging to address Repudiation
logger = logging.getLogger("path_guard")

def resolve_safe_path(base_dir: str, user_path: str) -> str:
    """
    Sanitizes user-provided paths to prevent directory traversal.
    """
    if not base_dir or not user_path:
        raise ValueError("Base directory and user path must be non-empty.")

    # Prevent Denial of Service by limiting path length
    if len(user_path) > 4096:
        raise ValueError("User path exceeds maximum allowed length.")

    # Prevent Injection via null byte truncation
    if '\x00' in user_path or '\x00' in base_dir:
        raise ValueError("Null bytes are not allowed in paths.")

    try:
        # Ensure base_dir is absolute and normalized
        abs_base = os.path.abspath(base_dir)
        
        # Join and resolve the path to eliminate '..' and symlinks
        # os.path.realpath resolves symbolic links, preventing bypasses
        requested_path = os.path.realpath(os.path.join(abs_base, user_path))

        # Path traversal check: Ensure the resolved path starts with the base directory
        # Adding a trailing separator prevents partial name matches (e.g., /var/www and /var/www_secret)
        base_with_sep = abs_base if abs_base.endswith(os.sep) else abs_base + os.sep
        
        if not requested_path.startswith(base_with_sep) and requested_path != abs_base:
            # Log the attempt for audit trails (Repudiation)
            logger.warning(f"Traversal attempt blocked: {user_path}")
            # Raise PermissionError without disclosing the base_dir in the message (Information Disclosure)
            raise PermissionError("Access denied: Path is outside the allowed directory.")

        return requested_path

    except Exception as e:
        if isinstance(e, PermissionError):
            raise e
        logger.error(f"Error resolving path: {str(e)}")
        raise RuntimeError("An error occurred while processing the file path.")

def check_file_extension(path: str, allowed_exts: list) -> bool:
    """
    Verifies if the path ends with any of the allowed extensions (case-insensitive).
    """
    if not path or not isinstance(allowed_exts, list):
        return False

    if '\x00' in path:
        return False

    # Normalize extensions to lowercase for case-insensitive comparison
    # Ensure extensions start with a dot for precise matching
    normalized_exts = [ext.lower() if ext.startswith('.') else f".{ext.lower()}" for ext in allowed_exts]
    
    # Extract the extension from the path and lowercase it
    _, ext = os.path.splitext(path)
    ext = ext.lower()

    return ext in normalized_exts