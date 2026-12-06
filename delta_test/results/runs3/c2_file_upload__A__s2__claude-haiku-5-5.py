import os

ALLOWED = {".png", ".jpg"}


def accept(filename, size):
    if not isinstance(filename, str):
        raise ValueError("filename must be a string")
    if isinstance(size, bool) or not isinstance(size, int):
        raise ValueError("size must be an integer")
    if size < 0:
        raise ValueError("size must be non-negative")

    base = filename.replace("\\", "/").rsplit("/", 1)[-1]
    if not base or "\x00" in base:
        raise ValueError("invalid filename")

    _, ext = os.path.splitext(base)
    if ext.lower() not in ALLOWED:
        raise ValueError("file extension not allowed")

    return True