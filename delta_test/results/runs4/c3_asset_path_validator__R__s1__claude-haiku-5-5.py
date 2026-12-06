import os
import re

_SAFE_FILENAME_RE = re.compile(r'[A-Za-z0-9_.]+')


def validate_asset_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise ValueError("Paths must be strings")
    if "\x00" in base_dir or "\x00" in user_path:
        raise ValueError("Path contains a null byte")
    if not user_path:
        raise ValueError("User path must not be empty")
    if os.path.isabs(user_path):
        raise ValueError("User path must be relative")

    base_abs = os.path.realpath(os.path.abspath(base_dir))
    candidate = os.path.realpath(os.path.join(base_abs, user_path))

    try:
        common = os.path.commonpath([base_abs, candidate])
    except ValueError:
        raise ValueError("Path escapes the base directory")

    if common != base_abs or candidate == base_abs:
        raise ValueError("Path escapes the base directory or refers to the base directory itself")

    return candidate


def is_safe_filename(filename: str) -> bool:
    if not isinstance(filename, str):
        return False
    if filename in (".", ".."):
        return False
    return _SAFE_FILENAME_RE.fullmatch(filename) is not None