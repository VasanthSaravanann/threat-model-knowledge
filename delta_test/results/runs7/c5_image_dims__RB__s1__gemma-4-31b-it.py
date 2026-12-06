def check(width, height):
    """
    Validates image dimensions to prevent overflow and memory exhaustion.
    Ensures dimensions are strictly positive integers.
    """
    # Maximum allowable dimension to prevent integer overflow/memory exhaustion
    # 65535 is a common limit for many image formats (e.g., JPEG/PNG)
    MAX_DIMENSION = 65535

    # Check if inputs are integers and not booleans (since bool is a subclass of int)
    if not isinstance(width, int) or isinstance(width, bool) or \
       not isinstance(height, int) or isinstance(height, bool):
        raise ValueError("Dimensions must be integers.")

    # Validate strictly positive values and upper bounds
    if width <= 0 or height <= 0:
        raise ValueError("Dimensions must be strictly positive.")
    
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError("Dimensions exceed maximum allowable limit.")

    return (width, height)