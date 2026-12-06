import os
from pathlib import Path

def save_user_content(filename: str, content: str, base_dir: str) -> str:
    if not filename:
        raise ValueError("Filename cannot be empty.")
    
    if '\0' in filename:
        raise ValueError("Filename contains invalid null bytes.")

    # Define a reasonable size limit to prevent DoS (e.g., 10MB)
    MAX_CONTENT_SIZE = 10 * 1024 * 1024
    if len(content.encode('utf-8')) > MAX_CONTENT_SIZE:
        raise ValueError("Content exceeds maximum allowed size.")

    try:
        # Resolve base_dir to absolute path to ensure consistent comparison
        base_path = Path(base_dir).resolve()
        
        # Join filename and resolve to eliminate '..' or '.' components
        # Path.joinpath handles the concatenation securely
        target_path = base_path.joinpath(filename).resolve()

        # Path Traversal Check: Ensure the resolved path starts with the base_path
        if not target_path.is_relative_to(base_path):
            raise PermissionError("Attempted directory traversal attack.")

        # Ensure we are not attempting to write to the directory itself
        if target_path == base_path:
            raise ValueError("Filename cannot resolve to the base directory.")

        # Write content securely
        # Using 'x' mode (exclusive creation) or 'w' depending on requirements; 
        # 'w' is used here for general persistence as per prompt.
        with open(target_path, 'w', encoding='utf-8') as f:
            f.write(content)

        return str(target_path)

    except (OSError, IOError) as e:
        # Generic error message to prevent Information Disclosure of internal paths/content
        raise IOError("A filesystem error occurred while saving the content.") from None