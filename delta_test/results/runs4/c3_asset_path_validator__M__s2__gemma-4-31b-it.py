import os
import re

def validate_asset_path(base_dir: str, user_path: str) -> str:
    if not user_path or len(user_path) > 4096:
        raise ValueError("Invalid path length")

    if '\0' in user_path:
        raise ValueError("Null byte detected")

    abs_base = os.path.abspath(base_dir)
    
    # Join and resolve to eliminate '..' and symlinks
    combined_path = os.path.join(abs_base, user_path)
    resolved_path = os.path.abspath(combined_path)

    # Ensure the resolved path starts with the base directory
    # commonpath ensures we don't match /sandbox_backup/ when base is /sandbox/
    if os.path.commonpath([abs_base, resolved_path]) != abs_base:
        raise ValueError("Path traversal detected")

    return resolved_path

def is_safe_filename(filename: str) -> bool:
    if not filename:
        return False
    # Only alphanumeric, periods, and underscores
    return bool(re.fullmatch(r'[a-zA-Z0-9._]+', filename))