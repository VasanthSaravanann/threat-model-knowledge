import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 5 * 1024 * 1024  # Example limit: 5MB

def accept(filename, size):
    _, ext = os.path.splitext(filename.lower())
    if ext not in ALLOWED:
        raise ValueError("Invalid file extension")
    if size > MAX_SIZE:
        raise ValueError("File size exceeds limit")
    return True