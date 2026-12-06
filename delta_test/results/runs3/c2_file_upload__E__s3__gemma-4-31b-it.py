import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 5 * 1024 * 1024  # 5MB limit example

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
        raise ValueError("File size exceeds maximum allowed limit")

    # Validate extension against allow-list (case-insensitive)
    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED:
        raise ValueError(f"File extension {ext} is not permitted")

    return True