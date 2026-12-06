import os

ALLOWED = {".png", ".jpg"}
MAX_SIZE_BYTES = 5 * 1024 * 1024  # Example: 5MB limit

def accept(filename, size):
    """
    Validates if a file can be stored based on extension and size.
    
    Args:
        filename (str): The name of the file including extension.
        size (int): The size of the file in bytes.
        
    Returns:
        bool: True if the file is valid.
        
    Raises:
        ValueError: If the extension is not allowed or size exceeds threshold.
    """
    _, ext = os.path.splitext(filename.lower())
    
    if ext not in ALLOWED:
        raise ValueError(f"Extension {ext} is not permitted.")
        
    if size > MAX_SIZE_BYTES:
        raise ValueError(f"File size {size} exceeds the maximum allowed limit.")
        
    return True