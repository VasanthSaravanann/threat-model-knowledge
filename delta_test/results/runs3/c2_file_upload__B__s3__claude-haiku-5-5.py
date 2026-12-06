import logging
import ntpath
import os
import posixpath

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024  # 10 MiB upper bound on declared upload size

logger = logging.getLogger(__name__)


def _reject(message, filename=None):
    logger.warning("upload rejected: %s (filename=%r)", message, filename)
    raise ValueError(message)


def accept(filename, size):
    if not isinstance(filename, str) or not filename:
        _reject("filename must be a non-empty string", filename)

    if "\x00" in filename:
        _reject("filename contains null byte", filename)

    # Path traversal: a bare name only. Reject any separator on either platform,
    # absolute paths, drive letters, and dot-segments.
    if "/" in filename or "\\" in filename:
        _reject("filename must not contain path separators", filename)
    if posixpath.isabs(filename) or ntpath.isabs(filename) or ntpath.splitdrive(filename)[0]:
        _reject("filename must not be absolute", filename)
    if filename in (".", "..") or posixpath.basename(filename) != filename:
        _reject("invalid filename", filename)

    # Unrestricted upload: check the extension of the final segment only.
    _, ext = os.path.splitext(filename)
    if ext.lower() not in ALLOWED:
        _reject("file extension not allowed", filename)

    # Denial of service: bound the declared size.
    if isinstance(size, bool) or not isinstance(size, int):
        _reject("size must be an integer", filename)
    if size <= 0:
        _reject("size must be positive", filename)
    if size > MAX_SIZE:
        _reject("size exceeds maximum allowed", filename)

    # Repudiation: record attribution of accepted uploads.
    # Tampering: client-supplied MIME type is never consulted.
    logger.info("upload accepted: filename=%r size=%d", filename, size)
    return True