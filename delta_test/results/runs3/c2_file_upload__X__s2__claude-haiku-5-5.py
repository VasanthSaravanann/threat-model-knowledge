import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024  # 10 MiB upper bound on declared upload size


def accept(filename, size):
    if not isinstance(filename, str):
        raise ValueError("filename must be a string")
    if not filename or len(filename) > 255:
        raise ValueError("invalid filename length")
    if any(ord(c) < 0x20 or ord(c) == 0x7F for c in filename):
        raise ValueError("control characters in filename")
    if "/" in filename or "\\" in filename or ":" in filename:
        raise ValueError("path separators not allowed in filename")
    if filename in (".", "..") or ".." in filename.split("."):
        # Reject traversal-style names outright.
        if filename in (".", "..") or any(part == "" for part in [filename]):
            raise ValueError("invalid filename")
    if os.path.basename(filename) != filename:
        raise ValueError("filename must not contain a path")

    _, ext = os.path.splitext(filename)
    if ext.lower() not in ALLOWED:
        raise ValueError("file extension not allowed")

    if isinstance(size, bool) or not isinstance(size, int):
        raise ValueError("size must be an integer")
    if size <= 0 or size > MAX_SIZE:
        raise ValueError("size out of allowed range")

    return True