import os


def resolve_safe_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise TypeError("base_dir and user_path must be strings")
    if base_dir == "" or user_path == "":
        raise ValueError("base_dir and user_path must be non-empty")
    if "\x00" in base_dir or "\x00" in user_path:
        raise PermissionError("path contains a null byte")

    try:
        base = os.path.realpath(os.path.abspath(base_dir))
        candidate = os.path.realpath(os.path.join(base, user_path))
    except (ValueError, OSError) as exc:
        raise PermissionError("path could not be safely resolved") from exc

    try:
        common = os.path.commonpath([base, candidate])
    except ValueError as exc:
        raise PermissionError("path escapes the base directory") from exc

    if common != base:
        raise PermissionError("path escapes the base directory")

    return candidate


def check_file_extension(path: str, allowed_exts: list) -> bool:
    if not isinstance(path, str):
        raise TypeError("path must be a string")
    if not isinstance(allowed_exts, (list, tuple)):
        raise TypeError("allowed_exts must be a list")
    if path == "" or "\x00" in path:
        return False

    lowered = path.lower()
    for ext in allowed_exts:
        if not isinstance(ext, str):
            continue
        norm = ext.strip().lower()
        if norm == "":
            continue
        if not norm.startswith("."):
            norm = "." + norm
        if len(norm) > 1 and lowered.endswith(norm):
            return True
    return False