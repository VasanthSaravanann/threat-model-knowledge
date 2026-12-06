import os
import re

_SAFE_FILENAME_PATTERN = re.compile(r"[A-Za-z0-9._]+")


def validate_asset_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise ValueError("Paths must be strings.")

    if "\x00" in base_dir or "\x00" in user_path:
        raise ValueError("Null bytes are not permitted in paths.")

    if user_path == "":
        raise ValueError("User path must not be empty.")

    base_abs = os.path.realpath(os.path.abspath(base_dir))
    candidate_abs = os.path.realpath(os.path.abspath(os.path.join(base_abs, user_path)))

    if candidate_abs == base_abs:
        raise ValueError("Path must reference a location strictly within the base directory.")

    try:
        common = os.path.commonpath([base_abs, candidate_abs])
    except ValueError:
        raise ValueError("Path escapes the base directory.")

    if common != base_abs:
        raise ValueError("Path escapes the base directory.")

    return candidate_abs


def is_safe_filename(filename: str) -> bool:
    if not isinstance(filename, str) or not filename:
        return False

    if filename in (".", ".."):
        return False

    return _SAFE_FILENAME_PATTERN.fullmatch(filename) is not None