import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024  # 10MB limit to prevent DoS

def accept(filename, size):
    if not filename or not isinstance(filename, str):
        raise ValueError("Invalid filename")

    if not isinstance(size, (int, float)) or size < 0:
        raise ValueError("Invalid size")

    if size > MAX_SIZE:
        raise ValueError("File size exceeds limit")

    # Prevent Path Traversal: Only take the base name
    base_name = os.path.basename(filename)
    
    # Prevent Unrestricted Upload: Check extension of the final segment
    _, ext = os.path.splitext(base_name)
    if ext.lower() not in ALLOWED:
        raise ValueError("Unsupported file extension")

    return True