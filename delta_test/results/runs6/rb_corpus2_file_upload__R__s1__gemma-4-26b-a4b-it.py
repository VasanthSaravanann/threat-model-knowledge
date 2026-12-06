import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 10485760  # Example limit: 10MB

def accept(filename, size):
    if size > MAX_SIZE:
        raise ValueError("File size exceeds limit")
    
    if os.path.basename(filename) != filename or "/" in filename or "\\" in filename:
        raise ValueError("Filename contains path components")
    
    _, ext = os.path.splitext(filename)
    if ext.lower() not in ALLOWED:
        raise ValueError("File extension not allowed")
    
    return True