import os
ALLOWED = {".png", ".jpg"}
MAX = 10_000_000
def accept(filename, size):
    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED: raise ValueError("type")
    if int(size) > MAX: raise ValueError("size")
    return True
