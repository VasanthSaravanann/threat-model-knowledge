import io
import re
import zipfile

MAX_ENTRIES = 10000
MAX_TOTAL_UNCOMPRESSED = 512 * 1024 * 1024
MAX_RATIO = 200
_DRIVE_RE = re.compile(r"^[A-Za-z]:")


def _check_name(name):
    if not isinstance(name, str) or name == "":
        raise ValueError("invalid member name")
    if "\x00" in name:
        raise ValueError("invalid member name")
    if name.startswith("/") or name.startswith("\\") or _DRIVE_RE.match(name):
        raise ValueError("absolute member name rejected")
    segments = re.split(r"[\\/]", name)
    if any(seg == ".." for seg in segments):
        raise ValueError("path traversal member name rejected")
    return name


def member_names(data):
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise ValueError("data must be bytes")
    try:
        with zipfile.ZipFile(io.BytesIO(bytes(data))) as zf:
            infos = zf.infolist()
    except Exception:
        raise ValueError("not a readable zip archive")

    if len(infos) > MAX_ENTRIES:
        raise ValueError("too many archive members")

    total = 0
    names = []
    for info in infos:
        file_size = int(info.file_size)
        compress_size = int(info.compress_size)
        total += file_size
        if total > MAX_TOTAL_UNCOMPRESSED:
            raise ValueError("archive declared uncompressed size exceeds limit")
        if compress_size == 0:
            if file_size > 0:
                raise ValueError("suspicious compression ratio")
        elif file_size // compress_size > MAX_RATIO:
            raise ValueError("suspicious compression ratio")
        names.append(_check_name(info.filename))

    return names