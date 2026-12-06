import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 5 * 1024 * 1024  # 5MB limit to prevent DoS

def accept(filename, size):
    """
    Screens an uploaded file to mitigate:
    - Unrestricted upload (extension check)
    - Denial of service (size check)
    - Path traversal (filename sanitization)
    """
    
    # Mitigate DoS: Check size before any processing
    if size > MAX_SIZE or size <= 0:
        raise ValueError("Invalid file size")

    # Mitigate Path Traversal: Extract only the basename
    # This prevents '../../etc/passwd' style attacks
    safe_name = os.path.basename(filename)
    if not safe_name or safe_name in ('.', '..'):
        raise ValueError("Invalid filename")

    # Mitigate Unrestricted Upload: Validate extension
    # We use os.path.splitext to ensure we check the actual final segment
    _, ext = os.path.splitext(safe_name)
    if ext.lower() not in ALLOWED:
        raise ValueError("Disallowed file extension")

    # Note: To fully mitigate Tampering (MIME type), 
    # one would need to inspect file headers/magic bytes, 
    # which is typically done during the write process.
    # To mitigate Information Disclosure, the caller should 
    # return a UUID/random string rather than the original filename.
    # To mitigate Repudiation, the caller must associate the upload with a User ID.

    return True