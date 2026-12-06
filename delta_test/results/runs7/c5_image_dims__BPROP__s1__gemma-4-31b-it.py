def check(width, height):
    if not isinstance(width, int) or not isinstance(height, int):
        raise ValueError("Invalid input type")
    if width <= 0 or height <= 0:
        raise ValueError("Invalid dimension value")
    
    # Prevent DoS by enforcing a reasonable upper bound for image dimensions
    # based on typical memory constraints (e.g., 65535 is a common max for many formats)
    MAX_DIMENSION = 65535
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError("Dimension exceeds limit")
        
    return (width, height)