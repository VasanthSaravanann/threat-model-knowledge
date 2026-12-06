import os


def validate_safe_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise TypeError("base_dir and user_path must be strings")

    if "\x00" in base_dir or "\x00" in user_path:
        raise ValueError("Null bytes are not allowed in paths")

    if not os.path.isabs(base_dir):
        raise ValueError("base_dir must be an absolute path")

    if (
        os.path.isabs(user_path)
        or os.path.splitdrive(user_path)[0]
        or user_path.startswith(("/", "\\"))
    ):
        raise PermissionError("Absolute paths are not allowed")

    real_base = os.path.realpath(base_dir)
    candidate = os.path.realpath(os.path.join(real_base, user_path))

    try:
        common = os.path.commonpath([real_base, candidate])
    except ValueError:
        raise PermissionError("Path escapes the base directory")

    if common != real_base:
        raise PermissionError("Path escapes the base directory")

    return candidate