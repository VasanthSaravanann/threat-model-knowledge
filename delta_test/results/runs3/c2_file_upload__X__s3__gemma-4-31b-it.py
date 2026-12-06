import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024  # 10MB limit to prevent DoS

def accept(filename, size):
    if not isinstance(filename, str) or not isinstance(size, (int, float)):
        raise ValueError("Invalid input types")

    # Prevent DoS: Bounded size check
    if size < 0 or size > MAX_SIZE:
        raise ValueError("File size exceeds limit or is invalid")

    # Prevent Path Traversal: Use only the basename to strip directory navigation
    base_name = os.path.basename(filename)
    if not base_name or base_name in ('.', '..'):
        raise ValueError("Invalid filename")

    # Prevent Unrestricted Upload: Check extension of the final segment
    _, ext = os.path.splitext(base_name)
    if ext.lower() not in ALLOWED:
        raise ValueError("Unsupported file extension")

    return True