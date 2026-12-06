import logging
import os
import re

_logger = logging.getLogger(__name__)

MAX_PATH_LENGTH = 4096
_SAFE_FILENAME_RE = re.compile(r"[A-Za-z0-9._]+")


def _reject(reason: str, detail: str) -> ValueError:
    # Full details go to the audit log; the exception carries only a generic message
    # so that resolved absolute paths are not disclosed to callers.
    _logger.warning("Rejected asset path (%s): %r", reason, detail)
    return ValueError("Invalid asset path")


def is_safe_filename(filename: str) -> bool:
    if not isinstance(filename, str):
        return False
    if filename in (".", ".."):
        return False
    return _SAFE_FILENAME_RE.fullmatch(filename) is not None


def validate_asset_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise _reject("wrong_type", repr((type(base_dir), type(user_path))))

    if "\x00" in user_path or "\x00" in base_dir:
        raise _reject("null_byte", repr(user_path))

    if len(user_path) > MAX_PATH_LENGTH:
        raise _reject("too_long", f"length={len(user_path)}")

    if user_path == "":
        raise _reject("empty", repr(user_path))

    if os.path.isabs(user_path):
        raise _reject("absolute_input", user_path)

    base = os.path.realpath(base_dir)
    candidate = os.path.realpath(os.path.join(base, user_path))

    if candidate == base:
        raise _reject("sandbox_root", user_path)

    try:
        common = os.path.commonpath([base, candidate])
    except ValueError:
        raise _reject("outside_sandbox", user_path)

    if common != base:
        raise _reject("traversal", user_path)

    return candidate