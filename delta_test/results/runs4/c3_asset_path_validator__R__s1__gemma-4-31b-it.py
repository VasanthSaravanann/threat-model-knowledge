import os
import re

def validate_asset_path(base_dir: str, user_path: str) -> str:
    if '\0' in user_path:
        raise ValueError("Path contains null bytes")
    
    base_dir = os.path.abspath(base_dir)
    # Join and normalize to resolve '..' and '.'
    full_path = os.path.abspath(os.path.join(base_dir, user_path))
    
    # Ensure the resolved path starts with the base_dir
    # commonpath returns the longest common sub-path
    if os.path.commonpath([base_dir]) != os.path.commonpath([base_dir, full_path]):
        raise ValueError("Path is outside the designated sandbox directory")
        
    return full_path

def is_safe_filename(filename: str) -> bool:
    if not filename:
        return False
    # Regex for alphanumeric, dots, and underscores
    return bool(re.fullmatch(r'[a-zA-Z0-9._]+', filename))