import os


def validate_safe_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise PermissionError("base_dir and user_path must be strings")

    if "\x00" in user_path or "\x00" in base_dir:
        raise PermissionError("Path contains a null byte")

    if os.path.isabs(user_path) or user_path.startswith(("/", "\\")):
        raise PermissionError("Absolute paths are not permitted")

    real_base = os.path.realpath(base_dir)
    candidate = os.path.join(real_base, user_path)
    real_target = os.path.realpath(candidate)

    try:
        common = os.path.commonpath([real_base, real_target])
    except ValueError:
        raise PermissionError("Resolved path is outside the base directory")

    if common != real_base:
        raise PermissionError("Resolved path is outside the base directory")

    return real_target