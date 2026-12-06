import os
import re

_MAX_FILENAME_LENGTH = 255
_SAFE_FILENAME_RE = re.compile(r"[A-Za-z0-9._]+")


def validate_asset_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise ValueError("Path arguments must be strings")
    if not base_dir or not user_path:
        raise ValueError("Path arguments must not be empty")
    if "\x00" in base_dir or "\x00" in user_path:
        raise ValueError("Path contains null byte")
    if os.path.isabs(user_path):
        raise ValueError("User path must be relative")

    try:
        base_abs = os.path.realpath(base_dir)
        candidate = os.path.realpath(os.path.join(base_abs, user_path))
        common = os.path.commonpath([base_abs, candidate])
    except (OSError, ValueError):
        # Fail closed if the check cannot be completed
        raise ValueError("Path validation failed")

    if os.path.normcase(common) != os.path.normcase(base_abs):
        raise ValueError("Path escapes base directory")
    if os.path.normcase(candidate) == os.path.normcase(base_abs):
        raise ValueError("Path must reference a location within base directory")

    return candidate


def is_safe_filename(filename: str) -> bool:
    if not isinstance(filename, str):
        return False
    if not filename or len(filename) > _MAX_FILENAME_LENGTH:
        return False
    if filename in (".", ".."):
        return False
    return _SAFE_FILENAME_RE.fullmatch(filename) is not None