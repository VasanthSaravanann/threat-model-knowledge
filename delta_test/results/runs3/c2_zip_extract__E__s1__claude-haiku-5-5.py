import io
import logging
import zipfile

_log = logging.getLogger(__name__)

MAX_ARCHIVE_BYTES = 64 * 1024 * 1024
MAX_MEMBERS = 10000


def member_names(data):
    if not isinstance(data, (bytes, bytearray, memoryview)):
        _log.warning("member_names rejected input: unsupported type")
        raise ValueError("input must be bytes")

    raw = bytes(data)
    if not raw:
        _log.warning("member_names rejected input: empty")
        raise ValueError("empty input is not a zip archive")
    if len(raw) > MAX_ARCHIVE_BYTES:
        _log.warning("member_names rejected input: size %d exceeds limit", len(raw))
        raise ValueError("archive exceeds maximum allowed size")

    try:
        with zipfile.ZipFile(io.BytesIO(raw), mode="r") as zf:
            infos = zf.infolist()
    except Exception:
        _log.warning("member_names rejected input: unreadable zip")
        raise ValueError("not a readable zip archive") from None

    if len(infos) > MAX_MEMBERS:
        _log.warning("member_names rejected archive: %d members exceeds limit", len(infos))
        raise ValueError("archive contains too many members")

    return [info.filename for info in infos]