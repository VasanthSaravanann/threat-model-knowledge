import os
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

def save_user_content(filename: str, content: str, base_dir: str) -> str:
    if not filename:
        logger.error("Filename cannot be empty")
        raise ValueError("Filename cannot be empty")

    if '\0' in filename:
        logger.error("Null byte detected in filename")
        raise ValueError("Invalid characters in filename")

    try:
        # Resolve base directory to absolute path to ensure consistent prefix checking
        base_path = Path(base_dir).resolve(strict=True)
        
        # Join and resolve the final path to eliminate '..' and symlinks
        # This prevents path traversal and symlink-based attacks
        target_path = (base_path / filename).resolve()

        # Strict containment check: ensure the resolved path is still under base_path
        if not target_path.is_relative_to(base_path):
            logger.error(f"Path traversal attempt detected: {filename}")
            raise PermissionError("Target path is outside the allowed directory")

        # Write content using a secure context manager
        # The resolve() call above handles the absolute path conversion
        target_path.write_text(content, encoding='utf-8')
        
        return str(target_path)

    except (OSError, RuntimeError) as e:
        logger.error(f"Filesystem error occurred: {str(e)}")
        raise IOError(f"Could not save file: {e}")