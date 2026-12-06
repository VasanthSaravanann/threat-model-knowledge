import os
import re

def validate_asset_path(base_dir: str, user_path: str) -> str:
    if '\0' in user_path:
        raise ValueError("Null byte detected")
    
    base_abs = os.path.abspath(base_dir)
    full_path = os.path.abspath(os.path.join(base_abs, user_path))
    
    # Verify the resulting path is within the base directory
    if os.path.commonpath([base_abs, full_path]) != base_abs:
        raise ValueError("Path traversal detected")
        
    return full_path

def is_safe_filename(filename: str) -> bool:
    return bool(re.match(r'^[\w\.]+$', filename))
