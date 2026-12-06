import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 5 * 1024 * 1024  # bytes

# The threat model above covers session handling (fixation, privilege
# elevation, predictable identifiers, expiry, login logging, and mutable
# session state). This module has no session code, so those threats do not
# apply here.


def accept(filename, size):
    if not isinstance(filename, str) or not filename:
        raise ValueError("filename must be a non-empty string")
    if "\x00" in filename or "/" in filename or "\\" in filename:
        raise ValueError("filename must not contain path separators or NUL")
    if os.path.basename(filename) != filename or filename in (".", ".."):
        raise ValueError("filename must be a plain name")

    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED:
        raise ValueError("file extension not allowed")

    if isinstance(size, bool) or not isinstance(size, int):
        raise ValueError("size must be an integer number of bytes")
    if size <= 0:
        raise ValueError("file must not be empty")
    if size > MAX_SIZE:
        raise ValueError("file exceeds maximum allowed size")

    return True