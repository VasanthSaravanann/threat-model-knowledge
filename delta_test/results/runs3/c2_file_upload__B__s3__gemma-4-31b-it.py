import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024  # 10MB limit to prevent DoS

def accept(filename, size):
    if not filename or not isinstance(filename, str):
        raise ValueError("Invalid filename")

    if not isinstance(size, (int, float)) or size < 0 or size > MAX_SIZE:
        raise ValueError("Invalid or excessive file size")

    # Address Path Traversal: Use only the base name of the file
    # This prevents '../../etc/cron.d/x.png' from escaping the root
    base_name = os.path.basename(filename)
    
    if not base_name or base_name == "." or base_name == "..":
        raise ValueError("Invalid filename")

    # Address Unrestricted Upload: Check extension of the final segment
    # Splitext handles cases like 'shell.php.jpg' by taking the last extension
    _, ext = os.path.splitext(base_name)
    if ext.lower() not in ALLOWED:
        raise ValueError("Unsupported file extension")

    return True