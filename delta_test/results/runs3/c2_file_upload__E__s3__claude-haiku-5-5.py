import logging
import os

ALLOWED = {".png", ".jpg"}
MAX_FILENAME_LENGTH = 255
MAX_SIZE = 10 * 1024 * 1024  # 10 MiB

_log = logging.getLogger(__name__)


def _reject(reason, filename):
    safe_name = repr(filename)[:100] if isinstance(filename, str) else type(filename).__name__
    _log.warning("upload rejected: reason=%s filename=%s", reason, safe_name)
    raise ValueError("upload rejected: " + reason)


def accept(filename, size):
    if not isinstance(filename, str):
        _reject("filename must be a string", filename)
    if not filename or len(filename) > MAX_FILENAME_LENGTH:
        _reject("filename length out of range", filename)
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in filename):
        _reject("filename contains control characters", filename)
    if "/" in filename or "\\" in filename or os.path.basename(filename) != filename:
        _reject("filename contains path components", filename)
    if filename in (".", ".."):
        _reject("invalid filename", filename)

    stem, ext = os.path.splitext(filename)
    if not stem or not ext:
        _reject("filename has no permitted extension", filename)
    if ext.lower() not in ALLOWED:
        _reject("extension not allowed", filename)

    if isinstance(size, bool) or not isinstance(size, int):
        _reject("size must be an integer", filename)
    if size <= 0:
        _reject("size must be positive", filename)
    if size > MAX_SIZE:
        _reject("size exceeds limit", filename)

    _log.info("upload accepted: filename=%s size=%d", filename[:100], size)
    return True