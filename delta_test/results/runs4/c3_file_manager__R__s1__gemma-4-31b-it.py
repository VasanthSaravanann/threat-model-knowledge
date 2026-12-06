import os
from pathlib import Path

def save_user_content(filename: str, content: str, base_dir: str) -> str:
    if not filename:
        raise ValueError("Filename cannot be empty")
    
    if '\0' in filename:
        raise ValueError("Filename contains null bytes")

    # Resolve base directory to absolute path
    base_path = Path(base_dir).resolve()
    
    # Join filename to base directory and resolve to remove '..' or symlinks
    target_path = (base_path / filename).resolve()

    # Security Check: Ensure the resolved path is still within the base directory
    if not str(target_path).startswith(str(base_path)):
        raise PermissionError("Directory traversal detected")

    try:
        # Ensure parent directories exist if filename contains sub-paths
        target_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(target_path, 'w', encoding='utf-8') as f:
            f.write(content)
            
        return str(target_path)
    except (OSError, IOError) as e:
        raise IOError(f"Filesystem error occurred: {e}")