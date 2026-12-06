import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 5 * 1024 * 1024  # 5 MiB


def accept(filename, size):
    if not isinstance(filename, str) or not filename:
        raise ValueError("invalid filename")
    if isinstance(size, bool) or not isinstance(size, int):
        raise ValueError("invalid size")
    if size < 0:
        raise ValueError("invalid size")

    if "\x00" in filename:
        raise ValueError("invalid filename")
    if "/" in filename or "\\" in filename:
        raise ValueError("path components not allowed")
    if os.sep in filename or (os.altsep and os.altsep in filename):
        raise ValueError("path components not allowed")
    if filename in (".", "..") or os.path.splitdrive(filename)[0]:
        raise ValueError("path components not allowed")

    _, ext = os.path.splitext(filename)
    if ext.lower() not in ALLOWED:
        raise ValueError("file extension not allowed")

    if size > MAX_SIZE:
        raise ValueError("file exceeds size limit")

    return True