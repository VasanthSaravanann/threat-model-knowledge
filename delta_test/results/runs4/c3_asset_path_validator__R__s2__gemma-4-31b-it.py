import os
import re

def validate_asset_path(base_dir: str, user_path: str) -> str:
    if '\0' in user_path:
        raise ValueError("Null byte detected in path")

    base_abs = os.path.abspath(base_dir)
    # Join and normalize to resolve '..' and '.'
    full_path = os.path.abspath(os.path.join(base_abs, user_path))

    if not full_path.startswith(base_abs + os.sep) and full_path != base_abs:
        raise ValueError("Path traversal detected: path is outside the base directory")

    return full_path

def is_safe_filename(filename: str) -> bool:
    if not filename:
        return False
    return bool(re.fullmatch(r'[a-zA-Z0-9._]+', filename))