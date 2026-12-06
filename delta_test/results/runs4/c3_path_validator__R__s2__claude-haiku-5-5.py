import os


def validate_safe_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise PermissionError("base_dir and user_path must be strings")

    if "\x00" in user_path or "\x00" in base_dir:
        raise PermissionError("Path contains a null byte")

    if not os.path.isabs(base_dir):
        raise PermissionError("Base directory must be an absolute path")

    if os.path.isabs(user_path) or user_path.startswith(("/", "\\")):
        raise PermissionError("Absolute user paths are not allowed")

    real_base = os.path.realpath(base_dir)
    candidate = os.path.join(real_base, user_path)
    real_candidate = os.path.realpath(candidate)

    try:
        common = os.path.commonpath([real_base, real_candidate])
    except ValueError:
        raise PermissionError("Path escapes the base directory")

    if os.path.normcase(common) != os.path.normcase(real_base):
        raise PermissionError("Path escapes the base directory")

    return real_candidate