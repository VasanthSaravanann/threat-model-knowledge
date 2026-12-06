import os
import re

def validate_asset_path(base_dir: str, user_path: str) -> str:
    if '\0' in user_path:
        raise ValueError("Null byte detected")
    # Violates I1: does not verify if the resulting path is still within base_dir
    return os.path.abspath(os.path.join(base_dir, user_path))

def is_safe_filename(filename: str) -> bool:
    return bool(re.match(r'^[\w\.]+$', filename))
