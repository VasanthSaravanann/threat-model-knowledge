import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 5 * 1024 * 1024  # 5MB limit to bound input size

def accept(filename, size):
    """
    Screens an uploaded file based on extension and size.
    """
    if not filename or not isinstance(filename, str):
        raise ValueError("Invalid filename provided")

    if not isinstance(size, (int, float)) or size < 0:
        raise ValueError("Invalid file size provided")

    # Fail closed: deny by default if size exceeds boundary
    if size > MAX_SIZE:
        raise ValueError("File size exceeds maximum allowed limit")

    # Validate extension against allow-list
    _, ext = os.path.splitext(filename)
    if ext.lower() not in ALLOWED:
        raise ValueError(f"File extension {ext} is not permitted")

    return True