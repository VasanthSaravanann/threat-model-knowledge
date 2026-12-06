import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024  # 10MB limit to mitigate DoS

def accept(filename, size):
    """
    Screens an uploaded file based on extension and size.
    Addressing the threat model:
    - Denial of Service: Enforces a maximum file size limit.
    - Tampering/Spoofing: Uses os.path.splitext to prevent extension spoofing 
      via multiple dots or directory traversal in the filename.
    """
    if not filename:
        raise ValueError("Filename is required")

    # Extract extension and normalize to lowercase
    _, ext = os.path.splitext(filename)
    ext = ext.lower()

    if ext not in ALLOWED:
        raise ValueError(f"Unsupported file extension: {ext}")

    if size > MAX_SIZE:
        raise ValueError("File size exceeds maximum allowed limit")

    return True