import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 5 * 1024 * 1024  # Example limit: 5MB

def accept(filename, size):
    if os.path.basename(filename) != filename:
        raise ValueError("Filename contains path components")
    
    if size > MAX_SIZE:
        raise ValueError("File size exceeds limit")
    
    _, ext = os.path.splitext(filename)
    if ext.lower() not in ALLOWED:
        raise ValueError("File extension not allowed")
        
    return True