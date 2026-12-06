def check(width, height):
    """
    Validates that image dimensions are strictly positive integers
    and within safe bounds to prevent overflow and memory exhaustion.
    """
    # Define a reasonable upper bound for image dimensions to prevent 
    # integer overflow and memory-based Denial of Service attacks.
    # 100,000 pixels is a common safe limit for standard image processing.
    MAX_DIMENSION = 100000

    for dim, name in [(width, "width"), (height, "height")]:
        # Ensure the dimension is an integer and not a boolean (bool is a subclass of int)
        if not isinstance(dim, int) or isinstance(dim, bool):
            raise ValueError(f"{name} must be an integer")
        
        # Ensure dimension is strictly positive
        if dim <= 0:
            raise ValueError(f"{name} must be a positive integer")
        
        # Prevent overflow/memory exploitation by checking upper bounds
        if dim > MAX_DIMENSION:
            raise ValueError(f"{name} exceeds maximum allowed dimension")

    return (width, height)