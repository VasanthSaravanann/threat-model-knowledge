import os

ALLOWED = {".png", ".jpg"}

def accept(filename, size):
    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED:
        raise ValueError("Invalid file extension")
    if size < 0:
        raise ValueError("Invalid file size")
    return True