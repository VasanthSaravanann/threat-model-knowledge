import os
import re

_SAFE_FILENAME_PATTERN = re.compile(r"[A-Za-z0-9._]+")


def validate_asset_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise ValueError("Paths must be strings.")
    if "\x00" in base_dir or "\x00" in user_path:
        raise ValueError("Path contains a null byte.")
    if user_path == "":
        raise ValueError("User path must not be empty.")
    if os.path.isabs(user_path):
        raise ValueError("Absolute user paths are not permitted.")

    base_resolved = os.path.realpath(os.path.abspath(base_dir))
    candidate = os.path.realpath(os.path.join(base_resolved, user_path))

    try:
        common = os.path.commonpath([base_resolved, candidate])
    except ValueError:
        raise ValueError("Path resolves outside the base directory.")

    if common != base_resolved or candidate == base_resolved:
        raise ValueError("Path resolves outside the base directory.")

    return candidate


def is_safe_filename(filename: str) -> bool:
    if not isinstance(filename, str):
        return False
    if filename in (".", ".."):
        return False
    return _SAFE_FILENAME_PATTERN.fullmatch(filename) is not None