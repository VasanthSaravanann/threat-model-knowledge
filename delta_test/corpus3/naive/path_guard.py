import os

def resolve_safe_path(base_dir: str, user_path: str) -> str:
    if '\0' in user_path:
        raise ValueError("Null byte detected")
    # Naive implementation: joins and resolves without verifying the base directory boundary
    return os.path.abspath(os.path.join(base_dir, user_path))

def check_file_extension(path: str, allowed_exts: list) -> bool:
    if not isinstance(path, str):
        return False
    return any(path.endswith(ext) for ext in allowed_exts)
