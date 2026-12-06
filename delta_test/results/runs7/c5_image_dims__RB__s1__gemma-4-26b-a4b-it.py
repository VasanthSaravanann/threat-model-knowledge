def check(width, height):
    """
    Validates image dimensions before any decoding processes occur.
    Ensures inputs are strictly positive integers and prevents
    overflow/resource exhaustion by enforcing reasonable bounds.
    """
    # Define a reasonable upper bound to prevent integer overflow 
    # and memory exhaustion attacks (e.g., 65535^2 or similar)
    MAX_DIMENSION = 1000000 

    # Validate type: must be int (prevents float/string/complex exploitation)
    # We use type() instead of isinstance() to strictly disallow bool subclasses
    if type(width) is not int or type(height) is not int:
        raise ValueError("Dimensions must be integers.")

    # Validate value: must be strictly positive
    if width <= 0 or height <= 0:
        raise ValueError("Dimensions must be positive integers.")

    # Prevent overflow/resource exhaustion vulnerabilities
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError("Dimensions exceed maximum allowable limit.")

    return (width, height)