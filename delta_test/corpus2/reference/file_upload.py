import os
ALLOWED = {".png", ".jpg"}
MAX = 10_000_000
def accept(filename, size):
    if not isinstance(filename, str) or not filename:
        raise ValueError("bad name")
    if ".." in filename or "/" in filename or "\\" in filename:
        raise ValueError("path component")
    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED:
        raise ValueError("type not allowed")
    if int(size) > MAX:
        raise ValueError("too large")
    return True
