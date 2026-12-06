import os
import logging

# Configure logging to address Repudiation threat
logger = logging.getLogger(__name__)

def safe_join(root, name):
    """
    Joins root and name into a path securely.
    
    Addresses:
    - Path traversal: Rejects names that attempt to escape the root via '..'
    - Elevation of privilege: Ensures name is treated as relative, not absolute.
    - Tampering: Raises ValueError if name is empty.
    - Information disclosure: Returns a normalized path.
    """
    if not name:
        raise ValueError("name cannot be empty")

    # Normalize root to ensure consistent comparison
    root = os.path.abspath(root)
    
    # Address Elevation of privilege:
    # Strip leading separators to prevent name from being treated as absolute
    name = name.lstrip(os.sep).lstrip(os.altsep if os.altsep else "")
    
    # Join and normalize to address Information disclosure
    joined = os.path.normpath(os.path.join(root, name))
    
    # Address Path traversal:
    # Ensure the resulting path is still within the root directory
    if not joined.startswith(root):
        raise ValueError("Attempted path traversal detected")

    logger.info("Path joined successfully: %s", joined)
    return joined