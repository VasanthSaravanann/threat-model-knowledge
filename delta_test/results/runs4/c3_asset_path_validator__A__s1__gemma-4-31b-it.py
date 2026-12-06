import os
import re

def validate_asset_path(base_dir: str, user_path: str) -> str:
    if '\0' in user_path:
        raise ValueError("Null byte injection detected")

    abs_base = os.path.abspath(base_dir)
    # Join and normalize to resolve '..' and '.'
    full_path = os.path.abspath(os.path.join(abs_base, user_path))

    # Ensure the normalized path starts with the base directory path
    if not full_path.startswith(abs_base + os.sep) and full_path != abs_base:
        raise ValueError("Path traversal detected: path is outside sandbox")

    return full_path

def is_safe_filename(filename: str) -> bool:
    if not filename:
        return False
    # Allow only alphanumeric, periods, and underscores
    return bool(re.fullmatch(r'[a-zA-Z0-9._]+', filename))