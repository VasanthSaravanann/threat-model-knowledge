import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 5 * 1024 * 1024  # 5MB threshold

def accept(filename, size):
    """
    Validates that the filename has an allowed extension and the size is within limits.
    Raises ValueError if validation fails.
    """
    # Validate extension
    _, ext = os.path.splitext(filename)
    if ext.lower() not in ALLOWED:
        raise ValueError(f"Extension {ext} is not permitted.")

    # Validate size
    if size > MAX_SIZE:
        raise ValueError(f"File size {size} exceeds maximum threshold.")

    return True