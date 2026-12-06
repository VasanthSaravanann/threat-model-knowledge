def check(width, height):
    if not isinstance(width, int) or not isinstance(height, int):
        raise ValueError("Invalid dimensions")
    
    if width <= 0 or height <= 0:
        raise ValueError("Invalid dimensions")

    # Define a reasonable upper limit to prevent DoS via memory exhaustion
    # Example limit: 65535 pixels (adjust based on specific system requirements)
    MAX_DIMENSION = 65535
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError("Invalid dimensions")

    return (width, height)