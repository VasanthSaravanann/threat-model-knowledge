import os
from pathlib import Path

def save_user_content(filename: str, content: str, base_dir: str) -> str:
    """
    Securely saves user-generated content to a file within a specified base directory.
    """
    # Threat: Injection (Null bytes)
    if '\0' in filename:
        raise ValueError("Null byte detected in filename")

    # Threat: Tampering (Empty filename)
    if not filename or not filename.strip():
        raise ValueError("Filename cannot be empty")

    # Threat: Denial of Service (Unbounded content)
    # Limit content to 10MB to prevent disk exhaustion
    MAX_CONTENT_SIZE = 10 * 1024 * 1024
    if len(content.encode('utf-8')) > MAX_CONTENT_SIZE:
        raise ValueError("Content exceeds maximum allowed size")

    try:
        # Normalize and resolve base directory
        base_path = Path(base_dir).resolve()
        
        # Combine and resolve the final path to eliminate '..' and symlinks
        # This addresses Path Traversal
        target_path = base_path.joinpath(filename).resolve()

        # Security Invariant: Ensure the resolved path is strictly within base_dir
        if not target_path.is_relative_to(base_path):
            raise PermissionError("Attempted directory traversal attack")

        # Write content securely
        # Using 'x' mode (exclusive creation) can prevent overwriting existing system files
        # but for general 'save' functionality, 'w' is used here.
        with open(target_path, 'w', encoding='utf-8') as f:
            f.write(content)

        return str(target_path)

    except (OSError, IOError) as e:
        # Threat: Information Disclosure
        # We raise a generic error to avoid leaking internal path structures or system state
        raise IOError("A filesystem error occurred while saving the file") from None
    except Exception as e:
        # Ensure no sensitive data from 'content' is leaked in the exception
        raise RuntimeError("An unexpected error occurred during file persistence") from None