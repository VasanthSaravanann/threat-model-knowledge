import logging
import os

ALLOWED = {".png", ".jpg"}
MAX_FILENAME_LENGTH = 255
MAX_SIZE = 10 * 1024 * 1024  # 10 MiB upper bound for accepted uploads

_log = logging.getLogger(__name__)


def _reject(reason, filename):
    safe_name = repr(filename)[:128] if isinstance(filename, str) else type(filename).__name__
    _log.warning("upload rejected: reason=%s filename=%s", reason, safe_name)
    raise ValueError(reason)


def accept(filename, size):
    if not isinstance(filename, str):
        _reject("filename must be a string", filename)
    if not filename or len(filename) > MAX_FILENAME_LENGTH:
        _reject("filename length out of bounds", filename)
    if not filename.isprintable():
        _reject("filename contains non-printable characters", filename)
    if any(c in filename for c in ("/", "\\", "\x00")):
        _reject("filename contains path separators or null bytes", filename)
    if os.path.basename(filename) != filename or filename in (".", ".."):
        _reject("filename must not contain path components", filename)

    stem, dot, ext = filename.rpartition(".")
    if not dot or not stem:
        _reject("filename has no extension or empty stem", filename)
    ext = "." + ext.lower()
    if ext not in ALLOWED:
        _reject("file extension not allowed", filename)

    if isinstance(size, bool) or not isinstance(size, int):
        _reject("size must be an integer", filename)
    if size <= 0:
        _reject("size must be positive", filename)
    if size > MAX_SIZE:
        _reject("size exceeds maximum", filename)

    _log.info("upload accepted: filename=%s size=%d", repr(filename)[:128], size)
    return True