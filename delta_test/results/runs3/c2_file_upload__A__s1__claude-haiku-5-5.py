import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024


def accept(filename, size):
    if not isinstance(filename, str) or not filename.strip():
        raise ValueError("filename must be a non-empty string")
    if "\x00" in filename:
        raise ValueError("filename contains a null byte")
    if "/" in filename or "\\" in filename or os.sep in filename or (os.altsep and os.altsep in filename):
        raise ValueError("filename must not contain path separators")
    if filename in (".", ".."):
        raise ValueError("invalid filename")

    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED:
        raise ValueError("file extension not allowed")

    if isinstance(size, bool) or not isinstance(size, int):
        raise ValueError("size must be an integer")
    if size <= 0:
        raise ValueError("size must be positive")
    if size > MAX_SIZE:
        raise ValueError("file too large")

    return True