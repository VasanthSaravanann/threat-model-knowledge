import os
import logging

# Configure logging to address Repudiation threat
logger = logging.getLogger(__name__)

def safe_join(root, name):
    """
    Safely joins a root directory and a name, preventing path traversal,
    elevation of privilege, and ensuring the result stays within the root.
    """
    if not name:
        # Address Tampering: Raise error for empty names to prevent returning root
        raise ValueError("name cannot be empty")

    # Address Denial of Service: Limit name length (e.g., 255 chars for standard filesystems)
    if len(name) > 255:
        raise ValueError("name exceeds maximum allowed length")

    # Normalize root to ensure consistent base
    root_abs = os.path.abspath(root)

    # Address Elevation of Privilege: 
    # If 'name' is absolute, os.path.join would discard 'root'.
    # We strip leading separators to treat 'name' as relative.
    name_stripped = name.lstrip(os.sep).lstrip('/')

    # Join paths
    joined = os.path.normpath(os.path.join(root_abs, name_stripped))

    # Address Path Traversal and Information Disclosure:
    # Ensure the resulting normalized path is still inside the root directory.
    if not joined.startswith(root_abs):
        raise ValueError("path traversal attempt detected")

    # Address Repudiation: Log the successful path construction
    logger.info(f"Path constructed: {joined}")

    return joined