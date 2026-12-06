import io
import re
import zipfile

MAX_TOTAL_UNCOMPRESSED_SIZE = 100 * 1024 * 1024  # 100 MiB declared uncompressed size limit

_DRIVE_RE = re.compile(r'^[A-Za-z]:')


def _check_name(name):
    if name.startswith('/') or name.startswith('\\') or _DRIVE_RE.match(name):
        raise ValueError("absolute member name refused: %r" % name)
    parts = re.split(r'[\\/]', name)
    if '..' in parts:
        raise ValueError("parent-directory member name refused: %r" % name)


def member_names(data):
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise ValueError("data must be bytes")
    try:
        with zipfile.ZipFile(io.BytesIO(bytes(data))) as zf:
            infos = zf.infolist()
    except (zipfile.BadZipFile, zipfile.LargeZipFile, OSError, EOFError,
            ValueError, RuntimeError, zlib_error()) as exc:
        raise ValueError("not a readable zip archive") from exc

    total = 0
    names = []
    for info in infos:
        _check_name(info.filename)
        total += info.file_size
        if total > MAX_TOTAL_UNCOMPRESSED_SIZE:
            raise ValueError("declared uncompressed size exceeds limit")
        names.append(info.filename)
    return names


def zlib_error():
    import zlib
    return zlib.error