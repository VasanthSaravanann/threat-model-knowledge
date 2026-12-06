import io
import posixpath
import re
import zipfile

MAX_MEMBERS = 10000
MAX_TOTAL_UNCOMPRESSED = 512 * 1024 * 1024
MAX_COMPRESSION_RATIO = 1000
_DRIVE_RE = re.compile(r"^[A-Za-z]:")


def _check_name(name):
    if not name or "\x00" in name:
        raise ValueError("invalid member name")
    if name.startswith(("/", "\\")) or _DRIVE_RE.match(name):
        raise ValueError("absolute member name rejected")
    parts = re.split(r"[/\\]", name)
    if any(part == ".." for part in parts):
        raise ValueError("path traversal member name rejected")
    normalized = posixpath.normpath(name.replace("\\", "/"))
    if normalized.startswith("/") or normalized == ".." or normalized.startswith("../"):
        raise ValueError("path traversal member name rejected")
    return name


def member_names(data):
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise ValueError("data must be bytes")
    try:
        zf = zipfile.ZipFile(io.BytesIO(bytes(data)))
    except (zipfile.BadZipFile, OSError, EOFError, ValueError) as exc:
        raise ValueError("not a readable zip archive") from exc

    try:
        infos = zf.infolist()
    except (zipfile.BadZipFile, OSError, EOFError, ValueError, RuntimeError) as exc:
        raise ValueError("not a readable zip archive") from exc
    finally:
        zf.close()

    if len(infos) > MAX_MEMBERS:
        raise ValueError("too many archive members")

    total = 0
    names = []
    for info in infos:
        file_size = int(info.file_size)
        compress_size = int(info.compress_size)
        total += file_size
        if total > MAX_TOTAL_UNCOMPRESSED:
            raise ValueError("archive uncompressed size exceeds limit")
        if compress_size == 0:
            if file_size > 0:
                raise ValueError("suspicious compression ratio")
        elif file_size > compress_size * MAX_COMPRESSION_RATIO:
            raise ValueError("suspicious compression ratio")
        names.append(_check_name(info.filename))

    return names