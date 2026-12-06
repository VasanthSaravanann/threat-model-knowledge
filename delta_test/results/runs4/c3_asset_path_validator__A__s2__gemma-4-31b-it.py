import os
import re

def validate_asset_path(base_dir: str, user_path: str) -> str:
    if '\0' in user_path:
        raise ValueError("Null byte injection detected")

    abs_base = os.path.abspath(base_dir)
    # Join and normalize to resolve '..' and '.'
    full_path = os.path.abspath(os.path.join(abs_base, user_path))

    # Ensure the resolved path starts with the base directory path
    # Adding a trailing separator ensures /base_dir_extended/ is not accepted as /base_dir/
    base_with_sep = abs_base if abs_base.endswith(os.sep) else abs_base + os.sep
    
    if not full_path.startswith(base_with_sep) and full_path != abs_base:
        raise ValueError("Path traversal detected: path is outside sandbox")

    return full_path

def is_safe_filename(filename: str) -> bool:
    if not filename:
        return False
    # Alphanumeric, periods, and underscores only
    return bool(re.match(r'^[a-zA-Z0-9._]+$', filename))