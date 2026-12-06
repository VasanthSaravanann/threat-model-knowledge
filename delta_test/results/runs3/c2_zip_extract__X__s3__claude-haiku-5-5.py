import hashlib
import logging
import re
import zipfile
import io

__all__ = ["member_names"]

_log = logging.getLogger(__name__)

MAX_MEMBERS = 10000
MAX_TOTAL_UNCOMPRESSED = 1 * 1024 * 1024 * 1024  # 1 GiB declared total
_DRIVE_RE = re.compile(r"^[A-Za-z]:")


def _is_safe_name(name):
    if not name or "\x00" in name:
        return False
    if name.startswith(("/", "\\")) or _DRIVE_RE.match(name):
        return False
    parts = re.split(r"[\\/]", name)
    if any(part == ".." for part in parts):
        return False
    return True


def member_names(data):
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise ValueError("archive data must be bytes")
    data = bytes(data)

    digest = hashlib.sha256(data).hexdigest()
    _log.info("inspecting archive sha256=%s size=%d", digest, len(data))

    try:
        with zipfile.ZipFile(io.BytesIO(data), "r") as zf:
            infos = zf.infolist()
    except (zipfile.BadZipFile, zipfile.LargeZipFile, EOFError,
            OSError, RuntimeError, ValueError, NotImplementedError,
            IndexError, KeyError, OverflowError, TypeError):
        raise ValueError("not a readable zip archive") from None
    except Exception:
        raise ValueError("not a readable zip archive") from None

    if len(infos) > MAX_MEMBERS:
        raise ValueError("archive contains too many members")

    total = 0
    names = []
    for info in infos:
        name = info.filename
        if not _is_safe_name(name):
            raise ValueError("archive contains an unsafe member name")
        total += max(0, int(info.file_size))
        if total > MAX_TOTAL_UNCOMPRESSED:
            raise ValueError("archive declared uncompressed size exceeds limit")
        names.append(name)

    return names