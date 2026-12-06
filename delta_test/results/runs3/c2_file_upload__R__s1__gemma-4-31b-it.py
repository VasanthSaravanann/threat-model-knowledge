import os

ALLOWED = {".png", ".jpg"}
SIZE_LIMIT = 10 * 1024 * 1024  # Example limit: 10MB

def accept(filename, size):
    if os.path.basename(filename) != filename:
        raise ValueError("Filename contains a path component")
    
    _, ext = os.path.splitext(filename)
    if ext.lower() not in ALLOWED:
        raise ValueError("File extension not allowed")
    
    if size > SIZE_LIMIT:
        raise ValueError("File size exceeds limit")
    
    return True