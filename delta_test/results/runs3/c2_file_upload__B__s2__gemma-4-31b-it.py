import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024  # 10MB limit to prevent DoS

def accept(filename, size):
    if size > MAX_SIZE:
        raise ValueError("File size exceeds limit")
    
    # Prevent path traversal by taking only the base name
    # This ensures filenames like '../../etc/passwd' become 'passwd'
    base_name = os.path.basename(filename)
    
    if not base_name:
        raise ValueError("Invalid filename")

    # Extract extension from the final segment only
    _, ext = os.path.splitext(base_name)
    
    # Case-insensitive check for allowed extensions
    if ext.lower() not in ALLOWED:
        raise ValueError("File type not allowed")
    
    return True