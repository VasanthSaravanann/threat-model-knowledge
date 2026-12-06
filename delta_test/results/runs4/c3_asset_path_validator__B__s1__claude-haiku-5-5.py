import logging
import os
import re

MAX_PATH_LENGTH = 4096
MAX_FILENAME_LENGTH = 255

_logger = logging.getLogger(__name__)
_SAFE_FILENAME_RE = re.compile(r"[A-Za-z0-9._]+")


def _reject(reason: str, context: str) -> None:
    _logger.warning("Rejected asset path (%s): %s", reason, context)
    raise ValueError("Invalid asset path")


def validate_asset_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        _reject("wrong type", repr(type(user_path)))

    if "\x00" in base_dir or "\x00" in user_path:
        _reject("null byte", repr(user_path))

    if len(base_dir) > MAX_PATH_LENGTH or len(user_path) > MAX_PATH_LENGTH:
        _reject("path too long", f"length={len(user_path)}")

    if not user_path or os.path.isabs(user_path):