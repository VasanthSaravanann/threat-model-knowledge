import os


def validate_safe_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise TypeError("paths must be strings")

    if not os.path.isabs(base_dir):
        raise ValueError("base_dir must be an absolute path")

    if "\x00" in user_path:
        raise ValueError("invalid path")

    if user_path.strip() == "":
        raise ValueError("empty path is not allowed")

    if os.path.isabs(user_path) or user_path.startswith(("/", "\\")):
        raise PermissionError("absolute paths are not allowed")

    drive, _ = os.path.splitdrive(user_path)
    if drive:
        raise PermissionError("drive-qualified paths are not allowed")

    real_base = os.path.realpath(base_dir)
    candidate = os.path.realpath(os.path.join(real_base, user_path))

    try:
        common = os.path.commonpath([real_base, candidate])
    except ValueError:
        raise PermissionError("path escapes base directory")

    if common != real_base:
        raise PermissionError("path escapes base directory")

    if candidate == real_base:
        raise ValueError("path must refer to an entry inside base directory")

    return candidate