import os
from pathlib import Path

def save_user_content(filename: str, content: str, base_dir: str) -> str:
    if not filename:
        raise ValueError("Filename cannot be empty.")
    
    if '\0' in filename:
        raise ValueError("Filename contains invalid null bytes.")

    # Resolve base_dir to absolute path to ensure consistent comparison
    base_path = Path(base_dir).resolve()
    
    # Join base_dir and filename, then resolve to remove '..' or symlinks
    target_path = (base_path / filename).resolve()

    # Security Check: Ensure the resolved path is still within the base directory
    if not target_path.is_relative_to(base_path):
        raise PermissionError("Directory traversal attempt detected.")

    try:
        # Ensure parent directories exist if the filename contains subdirectories
        target_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Write content to the file
        target_path.write_text(content, encoding='utf-8')
        
        return str(target_path)
    except (OSError, IOError) as e:
        # Handle filesystem errors gracefully
        raise RuntimeError(f"Failed to save file due to filesystem error: {e}")