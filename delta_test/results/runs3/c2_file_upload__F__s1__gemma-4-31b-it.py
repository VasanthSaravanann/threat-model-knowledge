import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024  # 10MB limit to prevent DoS

def accept(filename, size):
    if not filename or not isinstance(filename, str):
        raise ValueError("Invalid filename")

    if size < 0 or size > MAX_SIZE:
        raise ValueError("Invalid file size")

    # Normalize path to prevent directory traversal/spoofing
    # Extract extension from the base name to avoid path manipulation
    base_name = os.path.basename(filename)
    _, ext = os.path.splitext(base_name)
    
    # Case-insensitive extension check
    if ext.lower() not in ALLOWED:
        raise ValueError("Unsupported file type")

    return True