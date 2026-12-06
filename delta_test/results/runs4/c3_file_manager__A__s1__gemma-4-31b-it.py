import os
from pathlib import Path

def save_user_content(filename: str, content: str, base_dir: str) -> str:
    if not filename:
        raise ValueError("Filename cannot be empty.")
    
    if '\0' in filename:
        raise ValueError("Filename contains invalid null bytes.")

    base_path = Path(base_dir).resolve()
    
    # Join the base directory with the user-provided filename
    # Path.joinpath handles basic normalization
    target_path = base_path.joinpath(filename).resolve()

    # Security Check: Ensure the resolved path is still inside the base directory
    # This prevents directory traversal attacks (e.g., filename="../../etc/passwd")
    if not target_path.is_relative_to(base_path):
        raise PermissionError("Directory traversal attempt detected.")

    try:
        # Write content to the validated path
        target_path.write_text(content, encoding='utf-8')
        return str(target_path)
    except (OSError, IOError) as e:
        # Handle filesystem errors gracefully
        raise IOError(f"Failed to write file to disk: {e}")