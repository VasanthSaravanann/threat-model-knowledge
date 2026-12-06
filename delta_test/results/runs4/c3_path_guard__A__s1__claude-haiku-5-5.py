import os


def _require_clean_str(value, name):
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a str, not {type(value).__name__}")
    if value == "":
        raise ValueError(f"{name} must not be empty")
    if "\x00" in value:
        raise ValueError(f"{name} must not contain null bytes")


def resolve_safe_path(base_dir: str, user_path: str) -> str:
    """
    Resolve user_path relative to base_dir and return its absolute path.

    Raises:
        TypeError: if either argument is not a str.
        ValueError: if either argument is empty or contains null bytes.
        PermissionError: if the resolved path is not strictly within base_dir.
    """
    _require_clean_str(base_dir, "base_dir")
    _require_clean_str(user_path, "user_path")

    try:
        base = os.path.normcase(os.path.realpath(os.path.abspath(base_dir)))
        candidate = os.path.normcase(
            os.path.realpath(os.path.join(base, user_path))
        )
    except (OSError, ValueError) as exc:
        raise PermissionError("Path could not be safely resolved") from exc

    try:
        common = os.path.commonpath([base, candidate])
    except ValueError as exc:
        # Raised when paths reside on different drives (Windows)
        raise PermissionError("Path escapes the base directory") from exc

    if common != base or candidate == base:
        raise PermissionError("Path escapes or does not lie strictly within the base directory")

    # Return the resolved path using the original (non-normcased) form
    return os.path.realpath(os.path.join(os.path.realpath(os.path.abspath(base_dir)), user_path))


def check_file_extension(path: str, allowed_exts: list) -> bool:
    """
    Return True if path ends with any of the extensions in allowed_exts
    (case-insensitive). Returns False for malformed input rather than raising.
    """
    if not isinstance(path, str) or path == "" or "\x00" in path:
        return False

    if not isinstance(allowed_exts, (list, tuple, set, frozenset)):
        return False

    lowered = path.lower()
    for ext in allowed_exts:
        if not isinstance(ext, str) or ext == "" or "\x00" in ext:
            continue
        if lowered.endswith(ext.lower()):
            return True
    return False