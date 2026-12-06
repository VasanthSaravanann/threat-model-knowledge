import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024  # 10MB limit to prevent DoS

def accept(filename, size):
    if not filename or not isinstance(filename, str):
        raise ValueError("Invalid filename")
    
    if size < 0 or size > MAX_SIZE:
        raise ValueError("File size out of allowed range")

    # Normalize path to prevent directory traversal/injection
    # Extract the base name to ignore any directory paths provided in the filename
    base_name = os.path.basename(filename)
    
    # Check for empty filename after basename extraction
    if not base_name or base_name in ('.', '..'):
        raise ValueError("Invalid filename")

    # Case-insensitive extension check
    _, ext = os.path.splitext(base_name)
    if ext.lower() not in ALLOWED:
        raise ValueError(f"Extension {ext} not allowed")

    return True