import logging
import os
import re

ALLOWED = {".png", ".jpg"}
MAX_BYTES = 10 * 1024 * 1024
MAX_NAME_LENGTH = 255

_log = logging.getLogger(__name__)
_CONTROL = re.compile(r"[\x00-\x1f\x7f]")


def _reject(reason):
    _log.warning("upload rejected: %s", reason)
    raise ValueError("upload rejected")


def accept(filename, size):
    if not isinstance(filename, str) or not filename:
        _reject("missing filename")

    if len(filename) > MAX_NAME_LENGTH:
        _reject("filename too long: %r" % filename[:64])

    if _CONTROL.search(filename):
        _reject("control characters in filename: %r" % filename[:64])

    # Path traversal: the name must be a bare file name, never a path.
    if "/" in filename or "\\" in filename or ":" in filename:
        _reject("path separator in filename: %r" % filename[:64])
    if filename in (".", "..") or os.path.basename(filename) != filename:
        _reject("invalid filename: %r" % filename[:64])
    if filename.endswith((".", " ")):
        _reject("trailing dot or space: %r" % filename[:64])

    # Unrestricted upload: check the extension of the final segment only.
    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED:
        _reject("extension not allowed: %r" % filename[:64])

    # Denial of service: bound the declared size.
    if isinstance(size, bool) or not isinstance(size, int):
        _reject("size is not an integer")
    if size <= 0 or size > MAX_BYTES:
        _reject("size out of range: %d" % size)

    # Tampering: the client-supplied MIME type is never consulted.
    # Information disclosure: no stored path is returned or logged.
    _log.info("upload accepted: %r size=%d", filename[:64], size)
    return True