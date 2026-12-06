import hashlib
import io
import logging
import re
import zipfile

logger = logging.getLogger(__name__)

MAX_MEMBERS = 10000
MAX_TOTAL_UNCOMPRESSED = 1024 * 1024 * 1024
MAX_COMPRESSION_RATIO = 100
MAX_RATIO_CHECK_BYTES = 1024 * 1024

_DRIVE_RE = re.compile(r"^[A-Za-z]:")

ARCHIVE_DIGESTS = []


def _archive_digest(data):
    digest = hashlib.sha256(data).hexdigest()
    ARCHIVE_DIGESTS.append(digest)
    logger.info("inspected archive sha256=%s size=%d", digest, len(data))
    return digest


def _check_name(name):
    if not isinstance(name, str) or not name:
        raise ValueError("invalid member name")
    if "\x00" in name:
        raise ValueError("member name contains NUL")
    if name.startswith(("/", "\\")) or _DRIVE_RE.match(name):
        raise ValueError("absolute member name: %r" % name)
    parts = re.split(r"[\\/]+", name)
    if any(part == ".." for part in parts):
        raise ValueError("path traversal in member name: %r" % name)
    return name


def member_names(data):
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise ValueError("archive data must be bytes")
    data = bytes(data)

    _archive_digest(data)

    try:
        zf = zipfile.ZipFile(io.BytesIO(data))
    except Exception as exc:
        raise ValueError("not a readable zip archive") from exc

    with zf:
        try:
            infos = zf.infolist()
        except Exception as exc:
            raise ValueError("not a readable zip archive") from exc

        if len(infos) > MAX_MEMBERS:
            raise ValueError("too many members in archive")

        total = 0
        names = []
        for info in infos:
            declared = int(info.file_size)
            compressed = int(info.compress_size)
            total += declared
            if total > MAX_TOTAL_UNCOMPRESSED:
                raise ValueError("declared uncompressed size exceeds limit")
            if (
                declared > MAX_RATIO_CHECK_BYTES
                and compressed * MAX_COMPRESSION_RATIO < declared
            ):
                raise ValueError("suspicious compression ratio in member")
            names.append(_check_name(info.filename))

        return names