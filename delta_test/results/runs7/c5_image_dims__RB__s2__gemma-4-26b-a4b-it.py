def check(width, height):
    """
    Validates image dimensions before decoding.
    Ensures dimensions are strictly positive integers and prevents 
    potential overflow/memory exhaustion by enforcing reasonable bounds.
    """
    # Define a maximum dimension to prevent integer overflow or memory exhaustion
    # 32767 is a common limit for 16-bit signed integers, 
    # but we use a larger safe limit for modern 64-bit systems.
    MAX_DIMENSION = 65535

    # Validate type: must be int (and not bool, as bool is a subclass of int)
    if not isinstance(width, int) or isinstance(width, bool):
        raise ValueError("Width must be an integer.")
    if not isinstance(height, int) or isinstance(height, bool):
        raise ValueError("Height must be an integer.")

    # Validate value: must be strictly positive and within safe bounds
    if width <= 0 or height <= 0:
        raise ValueError("Dimensions must be positive integers.")
    
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError("Dimensions exceed maximum allowed limit.")

    return (width, height)