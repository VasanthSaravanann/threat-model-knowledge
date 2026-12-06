import os
from pathlib import Path

def save_user_content(filename: str, content: str, base_dir: str) -> str:
    """
    Securely saves user-generated content to a specified base directory.
    Prevents directory traversal and null-byte injection.
    """
    if not filename:
        raise ValueError("Filename cannot be empty.")

    if '\0' in filename:
        raise ValueError("Filename contains invalid null bytes.")

    try:
        # Resolve base_dir to an absolute, canonical path
        base_path = Path(base_dir).resolve(strict=True)
        
        # Join and resolve the target path to eliminate '..' or symlinks
        # Path.joinpath() + resolve() ensures we find the real destination
        target_path = base_path.joinpath(filename).resolve()

        # Security Invariant: Ensure the resolved path is still inside the base directory
        if not target_path.is_relative_to(base_path):
            raise PermissionError("Directory traversal attempt detected.")

        # Write content using a context manager to ensure the file is closed
        # Using mode 'w' with encoding 'utf-8' for consistent text persistence
        with target_path.open(mode='w', encoding='utf-8') as f:
            f.write(content)

        return str(target_path)

    except (OSError, IOError, RuntimeError) as e:
        # Fail closed: handle filesystem errors without leaking sensitive internal paths
        # in a production environment, log 'e' internally and raise a generic error.
        raise RuntimeError(f"An error occurred while persisting the file: {type(e).__name__}") from None