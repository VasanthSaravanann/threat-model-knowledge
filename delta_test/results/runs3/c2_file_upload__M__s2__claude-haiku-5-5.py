import os

ALLOWED = {".png", ".jpg"}


def accept(filename, size):
    if not isinstance(filename, str) or not filename:
        raise ValueError("filename must be a non-empty string")
    if "\x00" in filename or "/" in filename or "\\" in filename:
        raise ValueError("filename must not contain path separators or null bytes")
    if isinstance(size, bool) or not isinstance(size, int):
        raise ValueError("size must be an integer")
    if size <= 0:
        raise ValueError("size must be a positive number of bytes")

    stem, ext = os.path.splitext(filename)
    if not stem or ext.lower() not in ALLOWED:
        raise ValueError("file type not allowed")

    return True