import hashlib
import io
import logging
import re
import zipfile

__all__ = ["member_names", "MAX_TOTAL_UNCOMPRESSED", "MAX_MEMBERS", "MAX_RATIO"]

logger = logging.getLogger(__name__)

MAX_TOTAL_UNCOMPRESSED = 1024 * 1024 * 1024  # 1 GiB cap on summed declared sizes
MAX_MEMBERS = 10000
MAX_RATIO = 1000  # max declared uncompressed/compressed ratio per member

_DRIVE_RE = re.compile(r"^[A-Za-z]:")


def _is_safe_name(name):
    if not name or "\x00" in name:
        return False
    normalized = name.replace("\\", "/")
    if normalized.startswith("/") or _DRIVE_RE.match(normalized):
        return False
    for part in normalized.split("/"):
        if part == "..":
            return False
    return True


def member_names(data):
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise ValueError("archive data must be bytes")
    raw = bytes(data)

    digest = hashlib.sha256(raw).hexdigest()
    logger.info("inspecting zip archive sha256=%s size=%d", digest, len(raw))

    try:
        zf = zipfile.ZipFile(io.BytesIO(raw))
    except (zipfile.BadZipFile, zipfile.LargeZipFile, OSError, EOFError,
            ValueError, IndexError, KeyError) as exc:
        raise ValueError("not a readable zip archive") from exc

    try:
        try:
            infos = zf.infolist()
        except (zipfile.BadZipFile, OSError, EOFError, ValueError,
                IndexError, KeyError) as exc:
            raise ValueError("not a readable zip archive") from exc

        if len(infos) > MAX_MEMBERS:
            raise ValueError("archive has too many members")

        total = 0
        names = []
        for info in infos:
            name = info.filename
            if not _is_safe_name(name):
                raise ValueError("unsafe member name: %r" % (name,))

            size = int(info.file_size)
            comp = int(info.compress_size)
            total += size
            if total > MAX_TOTAL_UNCOMPRESSED:
                raise ValueError("archive declared uncompressed size exceeds limit")
            if comp == 0:
                if size > 0 and size > MAX_TOTAL_UNCOMPRESSED:
                    raise ValueError("member declared size exceeds limit")
            elif size > comp * MAX_RATIO:
                raise ValueError("member compression ratio exceeds limit")

            names.append(name)
        return names
    finally:
        zf.close()