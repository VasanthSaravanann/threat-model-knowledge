import os

ALLOWED_EXTENSIONS = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024  # 10MB limit example

def accept(filename, size):
    """
    Validates if an uploaded file is permitted based on extension and size.
    
    Args:
        filename (str): The name of the file.
        size (int): The size of the file in bytes.
        
    Returns:
        bool: True if the file is accepted.
        
    Raises:
        ValueError: If the file violates security constraints.
    """
    # Validate size (Fail closed if size is invalid/negative)
    if size <= 0 or size > MAX_SIZE:
        raise ValueError("Invalid file size.")

    # Validate extension (Case-insensitive check)
    _, ext = os.path.splitext(filename.lower())
    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError("Disallowed file type.")

    return True