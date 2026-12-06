import os

ALLOWED = {".png", ".jpg"}


def accept(filename, size):
    if not isinstance(filename, str) or not filename:
        raise ValueError("invalid filename")
    if "\x00" in filename or "/" in filename or "\\" in filename:
        raise ValueError("invalid filename")
    if filename in (".", "..") or filename.strip() != filename:
        raise ValueError("invalid filename")

    stem, ext = os.path.splitext(filename)
    if not stem:
        raise ValueError("invalid filename")
    if ext.lower() not in ALLOWED:
        raise ValueError("file type not allowed")

    if isinstance(size, bool) or not isinstance(size, int):
        raise ValueError("invalid size")
    if size <= 0:
        raise ValueError("empty or invalid file size")

    return True