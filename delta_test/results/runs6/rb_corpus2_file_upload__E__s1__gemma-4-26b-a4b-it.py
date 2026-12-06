import os

ALLOWED_EXTENSIONS = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024  # 10MB limit

def accept(filename, size):
    """
    Validates an uploaded file based on extension and size.
    
    Args:
        filename (str): The name of the file.
        size (int): The size of the file in bytes.
        
    Returns:
        bool: True if the file is valid.
        
    Raises:
        ValueError: If the file extension is not allowed or size exceeds limit.
    """
    # Validate size (Fail closed: deny if size is negative or too large)
    if size <= 0 or size > MAX_SIZE:
        raise ValueError("Invalid file size.")

    # Validate extension
    _, ext = os.path.splitext(filename.lower())
    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError("File type not allowed.")

    return True