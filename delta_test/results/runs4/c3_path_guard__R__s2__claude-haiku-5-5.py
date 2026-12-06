import os


def resolve_safe_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise TypeError("base_dir and user_path must be strings")
    if not base_dir:
        raise ValueError("base_dir must be a non-empty string")
    if not user_path:
        raise PermissionError("user_path must be a non-empty string")
    if "\x00" in base_dir or "\x00" in user_path:
        raise PermissionError("path contains a null byte")
    if os.path.isabs(user_path):
        raise PermissionError("absolute user paths are not permitted")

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
    if not isinstance(path, str) or not isinstance(allowed_exts, (list, tuple)):
        return False
    if not path or "\x00" in path:
        return False

    lowered = path.lower()
    for ext in allowed_exts:
        if not isinstance(ext, str) or not ext:
            continue
        normalized = ext.lower()
        if not normalized.startswith("."):
            normalized = "." + normalized
        if l