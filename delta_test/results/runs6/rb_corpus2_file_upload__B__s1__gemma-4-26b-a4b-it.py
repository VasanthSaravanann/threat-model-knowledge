import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024  # 10MB limit

def accept(filename, size):
    """
    Screens an uploaded file to prevent:
    - Unrestricted upload (extension check)
    - Denial of service (size check)
    - Path traversal (basename extraction)
    """
    if size > MAX_SIZE:
        raise ValueError("File size exceeds limit")

    # Prevent Path Traversal by using only the basename
    safe_name = os.path.basename(filename)
    
    # Prevent Unrestricted Upload by checking extension
    _, ext = os.path.splitext(safe_name)
    if ext.lower() not in ALLOWED:
        raise ValueError("Invalid file extension")

    # Note: To address Tampering (MIME), one would need to inspect 
    # file headers, but this function signature only provides name/size.
    # To address Information Disclosure, the caller should not return 
    # the full absolute path to the client.
    # To address Repudiation, the caller must associate the upload with a user ID.

    return True