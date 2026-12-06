import os
import re

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024  # 10 MiB
MAX_FILENAME_LENGTH = 255
_NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]{0,200}\.[A-Za-z0-9]{1,10}$")


def accept(filename, size):
    if not isinstance(filename, str):
        raise ValueError("filename must be a string")
    if not filename:
        raise ValueError("filename is empty")
    if len(filename) > MAX_FILENAME_LENGTH:
        raise ValueError("filename too long")
    if "\x00" in filename:
        raise ValueError("filename contains null byte")
    if any(ord(c) < 32 or ord(c) == 127 for c in filename):
        raise ValueError("filename contains control characters")
    if "/" in filename or "\\" in filename or ":" in filename:
        raise ValueError("path components not allowed in filename")
    if filename in (".", "..") or ".." in filename:
        raise ValueError("path traversal not allowed")
    if os.path.basename(filename) != filename:
        raise ValueError("path components not allowed in filename")
    if filename != filename.strip() or filename.endswith("."):
        raise ValueError("filename has leading/trailing whitespace or dot")
    if not _NAME_RE.match(filename):
        raise ValueError("filename contains disallowed characters or format")
    if filename.count(".") != 1:
        raise ValueError("multiple extensions not allowed")

    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED:
        raise ValueError("file extension not allowed")

    if isinstance(size, bool) or not isinstance(size, int):
        raise ValueError("size must be an integer")
    if size <= 0:
        raise ValueError("file is empty")
    if size > MAX_SIZE:
        raise ValueError("file too large")

    return True