import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 5 * 1024 * 1024  # 5 MiB


def accept(filename, size):
    if not isinstance(filename, str) or not filename:
        raise ValueError("invalid filename")
    if "\x00" in filename:
        raise ValueError("invalid filename")
    if "/" in filename or "\\" in filename or os.path.basename(filename) != filename:
        raise ValueError("path components are not allowed")
    if filename in (".", ".."):
        raise ValueError("invalid filename")

    _, ext = os.path.splitext(filename)
    if ext.lower() not in ALLOWED:
        raise ValueError("file extension not allowed")

    if isinstance(size, bool) or not isinstance(size, int):
        raise ValueError("invalid size")
    if size < 0:
        raise ValueError("invalid size")
    if size > MAX_SIZE:
        raise ValueError("file exceeds size limit")

    return True