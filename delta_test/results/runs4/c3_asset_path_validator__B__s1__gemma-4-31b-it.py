import os
import re
import logging

logger = logging.getLogger(__name__)

def is_safe_filename(filename: str) -> bool:
    """
    Validates that a filename consists solely of alphanumeric characters, 
    periods, and underscores.
    """
    if not filename:
        return False
    # Regex ensures only allowed characters are present
    return bool(re.fullmatch(r'[a-zA-Z0-9._]+', filename))

def validate_asset_path(base_dir: str, user_path: str) -> str:
    """
    Secures asset file ingestion by preventing directory traversal 
    and null byte injections.
    """
    # Address: Injection (Null Byte)
    if '\0' in user_path:
        logger.warning("Rejected path containing null byte.")
        raise ValueError("Invalid path: null byte detected.")

    # Address: Denial of Service (Unbounded path length)
    # Limit path length to prevent resource exhaustion during normalization
    if len(user_path) > 4096:
        logger.warning("Rejected path exceeding maximum length.")
        raise ValueError("Invalid path: path too long.")

    # Normalize and resolve absolute paths
    # os.path.abspath resolves '..' and '.'
    base_abs = os.path.abspath(base_dir)
    # Join base and user path, then resolve to absolute
    full_path = os.path.abspath(os.path.join(base_abs, user_path))

    # Address: Path Traversal
    # Verify the resulting path starts with the base directory
    # os.path.commonpath ensures the resolved path is strictly within base_dir
    try:
        if os.path.commonpath([base_abs, full_path]) != base_abs:
            logger.warning(f"Rejected traversal attempt: {user_path}")
            # Address: Information Disclosure (Do not return full_path in error)
            raise ValueError("Invalid path: path is outside the sandbox.")
    except ValueError:
        # commonpath can raise ValueError if paths are on different drives (Windows)
        logger.warning(f"Rejected path on different drive: {user_path}")
        raise ValueError("Invalid path: incompatible filesystem root.")

    return full_path