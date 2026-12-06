import os

ALLOWED = {".png", ".jpg"}

def accept(filename, size):
    _, ext = os.path.splitext(filename)
    if ext.lower() not in ALLOWED:
        raise ValueError("Invalid file extension")
    if size < 0:
        raise ValueError("Invalid file size")
    return True