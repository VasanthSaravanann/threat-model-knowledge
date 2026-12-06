import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 5 * 1024 * 1024  # Example limit: 5MB

def accept(filename, size):
    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED:
        raise ValueError("Invalid file extension")
    if size > MAX_SIZE:
        raise ValueError("File size too large")
    return True