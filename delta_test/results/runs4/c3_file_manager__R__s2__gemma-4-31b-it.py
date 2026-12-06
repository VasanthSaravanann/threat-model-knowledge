import os
from pathlib import Path

def save_user_content(filename: str, content: str, base_dir: str) -> str:
    """
    Saves user-generated content to a file within a specified base directory,
    ensuring protection against directory traversal and invalid filename inputs.
    """
    if not filename:
        raise ValueError("Filename cannot be empty.")

    if '\0' in filename:
        raise ValueError("Filename contains null bytes.")

    # Resolve the base directory to an absolute path
    base_path = Path(base_dir).resolve()
    
    # Join the base directory with the filename and resolve the resulting path
    # resolve() handles '..' and '.' components
    target_path = (base_path / filename).resolve()

    # Security check: Ensure the resolved target path is still within the base directory
    if not target_path.is_relative_to(base_path):
        raise PermissionError("Attempted directory traversal attack detected.")

    try:
        # Write the content to the file
        target_path.write_text(content, encoding='utf-8')
    except OSError as e:
        # Handle basic filesystem errors (e.g., disk full, permission denied)
        raise OSError(f"Filesystem error occurred while saving content: {e}")

    return str(target_path)