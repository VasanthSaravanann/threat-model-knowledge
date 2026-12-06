import logging
import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024  # 10 MiB upper bound on declared size

logger = logging.getLogger(__name__)


def accept(filename, size, user=None):
    # Attribution: every decision is logged against the uploading principal.
    who = repr(user) if user is not None else "anonymous"

    if not isinstance(filename, str) or not filename:
        logger.warning("upload rejected: invalid filename, user=%s", who)
        raise ValueError("invalid filename")

    # Path traversal: the name must be a single plain path segment.
    if "/" in filename or "\\" in filename or ":" in filename:
        logger.warning("upload rejected: path separator, user=%s name=%r", who, filename)
        raise ValueError("invalid filename")
    if any(ord(c) < 0x20 or ord(c) == 0x7F for c in filename):
        logger.warning("upload rejected: control character, user=%s name=%r", who, filename)
        raise ValueError("invalid filename")
    if filename in (".", "..") or ".." in filename.split("."):
        logger.warning("upload rejected: traversal token, user=%s name=%r", who, filename)
        raise ValueError("invalid filename")
    if os.path.basename(filename) != filename:
        logger.warning("upload rejected: not a basename, user=%s name=%r", who, filename)
        raise ValueError("invalid filename")

    # Unrestricted upload: check the extension of the final segment, case-insensitively.
    stem, ext = os.path.splitext(filename)
    if not stem or ext.lower() not in ALLOWED:
        logger.warning("upload rejected: extension not allowed, user=%s name=%r", who, filename)
        raise ValueError("file type not allowed")

    # Denial of service: bound the declared size.
    if isinstance(size, bool) or not isinstance(size, int):
        logger.warning("upload rejected: invalid size type, user=%s", who)
        raise ValueError("invalid size")
    if size <= 0 or size > MAX_SIZE:
        logger.warning("upload rejected: size out of range, user=%s size=%d", who, size)
        raise ValueError("file size out of range")

    # Tampering: MIME type from the client is never consulted; the decision
    # relies only on server-side name and size checks. Stored paths are not
    # returned, avoiding information disclosure.
    logger.info("upload accepted, user=%s name=%r size=%d", who, filename, size)
    return True