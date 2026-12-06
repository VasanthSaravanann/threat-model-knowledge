import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 5 * 1024 * 1024  # 5MB limit to mitigate DoS

def accept(filename, size):
    if not filename or not isinstance(filename, str):
        raise ValueError("Invalid filename")
    
    # Normalize and extract extension to prevent spoofing/tampering via path traversal
    name = os.path.basename(filename)
    _, ext = os.path.splitext(name)
    
    if ext.lower() not in ALLOWED:
        raise ValueError("File type not allowed")
    
    if size < 0 or size > MAX_SIZE:
        raise ValueError("File size exceeds limit or is invalid")
        
    return True