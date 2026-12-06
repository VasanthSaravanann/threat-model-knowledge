import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024  # 10MB limit to prevent DoS

def accept(filename, size):
    if not filename or not isinstance(filename, str):
        raise ValueError("Invalid filename")

    if size < 0 or size > MAX_SIZE:
        raise ValueError("File size out of allowed range")

    # Normalize filename to prevent directory traversal and case-sensitivity bypass
    # Extract extension from the base name only to prevent path manipulation
    basename = os.path.basename(filename)
    _, ext = os.path.splitext(basename)
    
    if ext.lower() not in ALLOWED:
        raise ValueError("Unsupported file extension")

    return True