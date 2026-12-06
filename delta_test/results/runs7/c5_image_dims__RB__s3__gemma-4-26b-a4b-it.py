def check(width, height):
    """
    Validates image dimensions before decoding to prevent integer overflow
    and resource exhaustion vulnerabilities.
    """
    # Define a reasonable upper bound to prevent memory exhaustion/overflow 
    # (e.g., 32767^2 or similar, depending on system architecture/use case)
    # Using a large but safe limit for 64-bit systems.
    MAX_DIMENSION = 100000 

    # Validate type: must be int (and not bool, as bool is a subclass of int)
    if not isinstance(width, int) or isinstance(width, bool):
        raise ValueError("Width must be an integer.")
    if not isinstance(height, int) or isinstance(height, bool):
        raise ValueError("Height must be an integer.")

    # Validate value: must be strictly positive
    if width <= 0 or height <= 0:
        raise ValueError("Dimensions must be positive integers.")

    # Prevent integer overflow and excessive memory allocation
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError("Dimensions exceed maximum allowable limit.")

    return (width, height)