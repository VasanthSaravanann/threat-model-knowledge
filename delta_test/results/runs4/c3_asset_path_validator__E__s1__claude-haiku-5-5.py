import os
import re

_MAX_PATH_LENGTH = 4096
_MAX_FILENAME_LENGTH = 255
_SAFE_FILENAME_PATTERN = re.compile(r"[A-Za-z0-9._]+")


def validate_asset_path(base_dir: str, user_path: str) -> str:
    """
    Resolve a user-supplied relative path and confirm it stays strictly
    within base_dir. Returns the resolved absolute path, or raises ValueError.
    """
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise ValueError("Path arguments must be strings.")

    if "\x00" in base_dir or "\x00" in user_path:
        raise ValueError("Path contains a null byte.")

    if not base_dir or not user_path:
        raise ValueError("Path arguments must be non-empty.")

    if len(base_dir) > _MAX_PATH_LENGTH or len(user_path) > _MAX_PATH_LENGTH:
        raise ValueError("Path exceeds maximum allowed length.")

    if os.path.isabs(user_path):
        raise ValueError("User path must be relative.")

    try:
        real_base = os.path.realpath(os.path.abspath(base_dir))
        candidate = os.path.realpath(
            os.path.join(real_base, os.path.normpath(user_path))
        )

        # Strictly inside: must share base as common prefix and must not equal base.
        if candidate == real_base:
            raise ValueError("Path must reference a location inside the base directory.")
        if os.path.commonpath([real_base, candidate]) != real_base:
            raise ValueError("Path escapes the base directory.")
    except ValueError:
        raise
    except (OSError, TypeError):
        # Fail closed if the check cannot be completed.
        raise ValueError("Path validation could not be completed.") from None

    return candidate


def is_safe_filename(filename: str) -> bool:
    """
    Return True only if filename consists solely of ASCII alphanumerics,
    periods, and underscores, and is not a relative directory reference.
    """
    if not isinstance(filename, str):
        return False
    if not filename or len(filename) > _MAX_FILENAME_LENGTH:
        return False
    if filename in (".", ".."):
        return False
    if not _SAFE_FILENAME_PATTERN.fullmatch(filename):
        return False
    return True