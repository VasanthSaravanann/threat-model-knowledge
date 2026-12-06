import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 5 * 1024 * 1024  # Example threshold: 5MB

def accept(filename, size):
    """
    Validates the filename extension and file size.
    Returns True if valid, otherwise raises ValueError.
    """
    # Validate extension
    _, ext = os.path.splitext(filename)
    if ext.lower() not in ALLOWED:
        raise ValueError(f"File extension {ext} is not permitted.")

    # Validate size
    if size > MAX_SIZE:
        raise ValueError(f"File size {size} exceeds the maximum threshold of {MAX_SIZE}.")

    return True