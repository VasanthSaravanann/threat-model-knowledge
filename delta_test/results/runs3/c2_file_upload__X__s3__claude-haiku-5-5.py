import string

ALLOWED = {".png", ".jpg"}
MAX_FILENAME_LENGTH = 255
MAX_SIZE = 10 * 1024 * 1024  # 10 MiB
_SAFE_CHARS = frozenset(string.ascii_letters + string.digits + "-_.")


def accept(filename, size):
    if not isinstance(filename, str):
        raise ValueError("filename must be a string")
    if not filename or len(filename) > MAX_FILENAME_LENGTH:
        raise ValueError("filename length is invalid")
    if any(ch not in _SAFE_CHARS for ch in filename):
        raise ValueError("filename contains disallowed characters")
    if filename in (".", "..") or filename.startswith("."):
        raise ValueError("filename must not be a relative or hidden path")

    stem, dot, ext = filename.rpartition(".")
    if not dot or not stem:
        raise ValueError("filename must have an extension")
    if "." + ext.lower() not in ALLOWED:
        raise ValueError("file extension is not allowed")
    if stem.endswith("."):
        raise ValueError("filename is malformed")

    if isinstance(size, bool) or not isinstance(size, int):
        raise ValueError("size must be an integer")
    if size <= 0:
        raise ValueError("size must be positive")
    if size > MAX_SIZE:
        raise ValueError("file exceeds maximum allowed size")

    return True