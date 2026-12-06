import os
import re

_SAFE_FILENAME_PATTERN = re.compile(r"[A-Za-z0-9._]+")


def validate_asset_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise ValueError("Paths must be strings.")

    if "\x00" in base_dir or "\x00" in user_path:
        raise ValueError("Path contains null byte.")

    if not user_path:
        raise ValueError("User path must not be empty.")

    if os.path.isabs(user_path):
        raise ValueError("User path must be relative.")

    real_base = os.path.realpath(os.path.abspath(base_dir))
    candidate = os.path.realpath(os.path.join(real_base, user_path))

    if candidate == real_base:
        raise ValueError("Path must resolve to a location strictly within base directory.")

    try:
        common = os.path.commonpath([real_base, candidate])
    except ValueError:
        raise ValueError("Path escapes base directory.")

    if common != real_base:
        raise ValueError("Path escapes base directory.")

    return candidate


def is_safe_filename(filename: str) -> bool:
    if not isinstance(filename, str):
        return False
    if filename in (".", ".."):
        return False
    return _SAFE_FILENAME_PATTERN.fullmatch(filename) is not None