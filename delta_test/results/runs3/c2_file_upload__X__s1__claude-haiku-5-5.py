import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024  # 10 MiB
MAX_NAME_LENGTH = 255
_FORBIDDEN_CHARS = set('/\\:*?"<>|')


def accept(filename, size):
    if not isinstance(filename, str):
        raise ValueError("filename must be a string")
    if not filename or len(filename) > MAX_NAME_LENGTH:
        raise ValueError("invalid filename length")
    if filename != filename.strip():
        raise ValueError("filename must not have leading or trailing whitespace")
    if filename in (".", ".."):
        raise ValueError("invalid filename")
    if any(ord(c) < 32 or ord(c) == 127 for c in filename):
        raise ValueError("filename contains control characters")
    if any(c in _FORBIDDEN_CHARS for c in filename):
        raise ValueError("filename contains forbidden characters")
    if os.path.basename(filename) != filename:
        raise ValueError("filename must not contain path components")

    if "." not in filename:
        raise ValueError("filename has no extension")
    stem, _, ext = filename.rpartition(".")
    if not stem:
        raise ValueError("filename has no base name")
    if stem.endswith(".") or stem.endswith(" "):
        raise ValueError("invalid filename")
    if "." + ext.lower() not in ALLOWED:
        raise ValueError("file type not allowed")

    if isinstance(size, bool) or not isinstance(size, int):
        raise ValueError("size must be an integer")
    if size <= 0:
        raise ValueError("size must be positive")
    if size > MAX_SIZE:
        raise ValueError("file too large")

    return True