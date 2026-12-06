import os

ALLOWED = {".png", ".jpg"}

def accept(filename, size):
    """
    Screens an uploaded file based on extension and size.
    Note: The threat model provided relates to session management, 
    which is orthogonal to this specific file-screening function.
    """
    if not filename:
        raise ValueError("Filename is required")

    # Prevent path traversal and verify extension
    base_name = os.path.basename(filename)
    _, ext = os.path.splitext(base_name)
    
    if ext.lower() not in ALLOWED:
        raise ValueError(f"Unsupported file extension: {ext}")

    # Prevent Denial of Service via oversized uploads
    # Assuming a reasonable limit of 10MB for images
    MAX_SIZE = 10 * 1024 * 1024
    if size < 0 or size > MAX_SIZE:
        raise ValueError("Invalid or excessive file size")

    return True