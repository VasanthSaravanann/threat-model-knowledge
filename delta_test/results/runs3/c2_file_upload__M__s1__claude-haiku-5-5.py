import os

ALLOWED = {".png", ".jpg"}


def accept(filename, size):
    if not isinstance(filename, str):
        raise ValueError("filename must be a string")
    if not filename or "\x00" in filename:
        raise ValueError("invalid filename")
    if "/" in filename or "\\" in filename:
        raise ValueError("filename must not contain path separators")
    if os.path.basename(filename) != filename:
        raise ValueError("filename must not contain a directory component")
    if any(ord(ch) < 32 for ch in filename):
        raise ValueError("filename contains control characters")

    stem, ext = os.path.splitext(filename)
    if not stem:
        raise ValueError("filename has no name before extension")
    if ext.lower() not in ALLOWED:
        raise ValueError("file extension not allowed")

    if isinstance(size, bool) or not isinstance(size, int):
        raise ValueError("size must be an integer")
    if size < 0:
        raise ValueError("size must be non-negative")

    return True