import os

ALLOWED = {".png", ".jpg"}
SIZE_LIMIT = 10 * 1024 * 1024  # Example limit, adjust as needed if specified

def accept(filename, size):
    # Check for path components
    if os.path.basename(filename) != filename or "/" in filename or "\\" in filename:
        raise ValueError("Filename contains a path component")

    # Check extension
    _, ext = os.path.splitext(filename)
    if ext.lower() not in ALLOWED:
        raise ValueError("File extension not allowed")

    # Check size limit (Assuming a default limit if not provided in spec, 
    # but the function signature accepts size, so we check against a threshold)
    # Since the spec doesn't define the limit value, we define a constant.
    if size > SIZE_LIMIT:
        raise ValueError("File size exceeds limit")

    return True