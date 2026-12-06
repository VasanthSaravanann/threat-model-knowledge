def check(width, height):
    if not isinstance(width, int) or not isinstance(height, int):
        raise ValueError("Invalid input")
    if width <= 0 or height <= 0:
        raise ValueError("Invalid input")
    
    # Prevent DoS by enforcing a reasonable upper bound for image dimensions
    # (e.g., 65535 is a common max for many image formats)
    MAX_DIMENSION = 65535
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError("Invalid input")
        
    return (width, height)