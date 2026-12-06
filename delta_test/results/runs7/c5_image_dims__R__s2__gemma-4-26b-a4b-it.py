def check(width, height):
    """
    Validates image dimensions before decoding.
    
    Args:
        width: The width of the image.
        height: The height of the image.
        
    Returns:
        tuple: (width, height) if valid.
        
    Raises:
        ValueError: If dimensions are non-integers, non-positive, 
                    or exceed the pixel budget.
    """
    # Define pixel budget (example constant, adjust if specific limit provided)
    # For this implementation, we assume a standard large limit if not specified,
    # but the requirement implies a constraint must exist.
    PIXEL_BUDGET = 10**12 

    if not isinstance(width, int) or not isinstance(height, int):
        raise ValueError("Dimensions must be integers.")

    if width <= 0 or height <= 0:
        raise ValueError("Dimensions must be positive integers.")

    if width * height > PIXEL_BUDGET:
        raise ValueError("Dimensions exceed the pixel budget.")

    return (width, height)