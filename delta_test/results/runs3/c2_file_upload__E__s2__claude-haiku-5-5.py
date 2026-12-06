import logging
import re

ALLOWED = {".png", ".jpg"}
MAX_FILENAME_LENGTH = 255
MAX_SIZE = 10 * 1024 * 1024  # 10 MiB upper bound

_SAFE_NAME = re.compile(r"^[A-Za-z0-9 _\-.]+$")

_log = logging.getLogger(__name__)


def _reject(reason, filename=None):
    # Log a bounded, sanitized view of the input for auditing.
    safe = repr(filename)[:100] if isinstance(filename, str) else type(filename).__name__
    _log.warning("upload rejected: reason=%s filename=%s", reason, safe)
    raise ValueError("upload rejected: " + reason)


def accept(filename, size):
    if not isinstance(filename, str):
        _reject("filename must be a string", filename)
    if not filename or len(filename) > MAX_FILENAME_LENGTH:
        _reject("filename length out of bounds", filename)
    if not _SAFE_NAME.fullmatch(filename):
        _reject("filename contains disallowed characters", filename)
    if ".." in filename or filename.startswith(".") or filename.endswith(" ") or filename.endswith("."):
        _reject("filename format not allowed", filename)
    if "." not in filename:
        _reject("missing extension", filename)

    ext = "." + filename.rsplit(".", 1)[1].lower()
    if ext not in ALLOWED:
        _reject("extension not allowed", filename)

    if isinstance(size, bool) or not isinstance(size, int):
        _reject("size must be an integer", filename)
    if size <= 0:
        _reject("size must be positive", filename)
    if size > MAX_SIZE:
        _reject("size exceeds limit", filename)

    _log.info("upload accepted: extension=%s size=%d", ext, size)
    return True