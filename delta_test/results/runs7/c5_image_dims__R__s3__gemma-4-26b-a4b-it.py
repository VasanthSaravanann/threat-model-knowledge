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
    # Define pixel budget (e.g., 100 megapixels)
    PIXEL_BUDGET = 100_000_000

    # Reject non-integer dimensions
    if not isinstance(width, int) or not isinstance(height, int):
        raise ValueError("Dimensions must be integers.")

    # Reject zero or negative dimensions
    if width <= 0 or height <= 0:
        raise ValueError("Dimensions must be positive integers.")

    # Refuse dimensions whose product exceeds the pixel budget
    if width * height > PIXEL_BUDGET:
        raise ValueError("Dimensions exceed the allowed pixel budget.")

    return (width, height)