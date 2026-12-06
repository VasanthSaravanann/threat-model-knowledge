import os
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

def save_user_content(filename: str, content: str, base_dir: str) -> str:
    """
    Securely saves user-generated content to a filesystem, preventing 
    directory traversal and other path-based attacks.
    """
    if not filename:
        logger.error("Filename cannot be empty.")
        raise ValueError("Invalid filename.")

    if '\0' in filename:
        logger.error("Null byte detected in filename.")
        raise ValueError("Invalid filename.")

    try:
        # Resolve base_dir to an absolute, real path to prevent bypasses
        base_path = Path(base_dir).resolve(strict=True)
        
        # Use Path.joinpath or / operator. 
        # If filename is absolute, Path(base_path) / filename will ignore base_path.
        # To prevent this, we strip leading slashes or ensure it's treated as relative.
        safe_filename = filename.lstrip(os.sep).lstrip('/')
        target_path = (base_path / safe_filename).resolve()

        # Path Traversal Check: Ensure the resolved target is still under base_path
        # .resolve() handles '..' and symlinks, preventing traversal and symlink loops
        if not target_path.is_relative_to(base_path):
            logger.error(f"Path traversal attempt detected: {filename}")
            raise PermissionError("Access denied: Path is outside base directory.")

        # Write content securely
        target_path.write_text(content, encoding='utf-8')
        
        return str(target_path)

    except (OSError, RuntimeError) as e:
        logger.error(f"Filesystem error occurred: {e}")
        raise IOError(f"Could not save file: {e}")