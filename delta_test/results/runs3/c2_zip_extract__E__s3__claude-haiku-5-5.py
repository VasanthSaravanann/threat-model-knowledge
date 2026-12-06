import io
import logging
import zipfile

_log = logging.getLogger(__name__)

MAX_INPUT_BYTES = 100 * 1024 * 1024  # 100 MiB upper bound on uploaded archive
MAX_MEMBERS = 10000                  # upper bound on returned entries


def member_names(data):
    """Return the list of member names contained in a zip archive.

    data: bytes of a zip file.
    Raises ValueError if the input is not a readable zip archive or
    violates the size limits.
    """
    if not isinstance(data, (bytes, bytearray, memoryview)):
        _log.warning("zip inspection rejected: input is not bytes-like (type=%s)",
                     type(data).__name__)
        raise ValueError("data must be bytes")

    raw = bytes(data)
    size = len(raw)
    if size == 0:
        _log.warning("zip inspection rejected: empty input")
        raise ValueError("not a readable zip archive: empty input")
    if size > MAX_INPUT_BYTES:
        _log.warning("zip inspection rejected: input size %d exceeds limit %d",
                     size, MAX_INPUT_BYTES)
        raise ValueError("zip archive exceeds maximum allowed size")

    try:
        with zipfile.ZipFile(io.BytesIO(raw), mode="r") as archive:
            infos = archive.infolist()
            if len(infos) > MAX_MEMBERS:
                _log.warning("zip inspection rejected: %d members exceeds limit %d",
                             len(infos), MAX_MEMBERS)
                raise ValueError("zip archive contains too many members")
            names = [info.filename for info in infos]
    except ValueError:
        raise
    except (zipfile.BadZipFile, zipfile.LargeZipFile, EOFError,
            OSError, RuntimeError, NotImplementedError, KeyError,
            IndexError, UnicodeError, ValueError) as exc:
        _log.warning("zip inspection failed: input_size=%d error=%s",
                     size, type(exc).__name__)
        raise ValueError("not a readable zip archive") from None
    except Exception as exc:
        # Fail closed on any unexpected parser failure.
        _log.error("zip inspection failed unexpectedly: input_size=%d error=%s",
                   size, type(exc).__name__)
        raise ValueError("not a readable zip archive") from None

    _log.info("zip inspection succeeded: input_size=%d members=%d",
              size, len(names))
    return names