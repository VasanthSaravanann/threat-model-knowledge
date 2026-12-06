import os


def resolve_safe_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise TypeError("base_dir and user_path must be strings")
    if not base_dir or not base_dir.strip():
        raise ValueError("base_dir must be a non-empty string")
    if not user_path or not user_path.strip():
        raise ValueError("user_path must be a non-empty string")
    if "\x00" in base_dir or "\x00" in user_path:
        raise ValueError("paths must not contain null bytes")

    if os.path.isabs(user_path) or os.path.splitdrive(user_path)[0]:
        raise PermissionError("absolute paths are not permitted")

    try:
        base = os.path.realpath(os.path.abspath(base_dir))
        candidate = os.path.realpath(os.path.join(base, user_path))
        common = os.path.commonpath([base, candidate])
    except (OSError, ValueError) as exc:
        raise PermissionError("path cannot be safely resolved") from exc

    if common != base or candidate == base:
        raise PermissionError("path escapes the base directory")

    return candidate


def check_file_extension(path: str, allowed_exts: list) -> bool:
    if not isinstance(path, str) or not path or "\x00" in path:
        return False
    if not isinstance(allowed_exts, (list, tuple)):
        return False

    lowered_path = path.lower()
    for ext in allowed_exts:
        if not isinstance(ext, str) or not ext or "\x00" in ext:
            continue
        if lowered_path.endswith(ext.lower()):
            return True
    return False