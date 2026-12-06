import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 5 * 1024 * 1024  # Example: 5MB limit

def accept(filename, size):
    """
    Screens an uploaded file based on extension and size.
    """
    if not filename or not isinstance(filename, str):
        raise ValueError("Invalid filename provided")

    if not isinstance(size, (int, float)) or size < 0:
        raise ValueError("Invalid file size provided")

    # Bound the size of the input
    if size > MAX_SIZE:
        raise ValueError("File size exceeds maximum limit")

    # Validate extension against allow-list
    # Use os.path.splitext to handle paths and multiple dots securely
    _, ext = os.path.splitext(filename)
    
    # Case-insensitive check for the extension
    if ext.lower() not in ALLOWED:
        raise ValueError(f"File type {ext} is not allowed")

    return True