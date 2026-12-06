import io
import logging
import zipfile

MAX_ARCHIVE_BYTES = 100 * 1024 * 1024
MAX_MEMBERS = 10000

_log = logging.getLogger(__name__)


def member_names(data):
    if not isinstance(data, (bytes, bytearray)):
        _log.warning("zip inspection rejected: input is not bytes")
        raise ValueError("input must be bytes")
    size = len(data)
    if size == 0:
        _log.warning("zip inspection rejected: empty input")
        raise ValueError("not a readable zip archive")
    if size > MAX_ARCHIVE_BYTES:
        _log.warning("zip inspection rejected: size %d exceeds limit %d", size, MAX_ARCHIVE_BYTES)
        raise ValueError("archive exceeds maximum allowed size")

    try:
        with zipfile.ZipFile(io.BytesIO(bytes(data)), mode="r") as zf:
            names = zf.namelist()
    except (zipfile.BadZipFile, zipfile.LargeZipFile, EOFError, OSError,
            RuntimeError, ValueError, TypeError, NotImplementedError, KeyError,
            IndexError, OverflowError, MemoryError):
        _log.warning("zip inspection failed: input (%d bytes) is not a readable zip", size)
        raise ValueError("not a readable zip archive")
    except Exception:
        _log.warning("zip inspection failed unexpectedly for %d-byte input", size)
        raise ValueError("not a readable zip archive")

    if len(names) > MAX_MEMBERS:
        _log.warning("zip inspection rejected: %d members exceeds limit %d", len(names), MAX_MEMBERS)
        raise ValueError("archive contains too many members")

    _log.info("zip inspection ok: %d members from %d-byte archive", len(names), size)
    return list(names)