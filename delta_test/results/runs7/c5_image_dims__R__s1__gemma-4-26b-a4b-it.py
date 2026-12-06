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

    # Check if dimensions are integers
    if not isinstance(width, int) or not isinstance(height, int):
        raise ValueError("Dimensions must be integers.")

    # Check if dimensions are positive
    if width <= 0 or height <= 0:
        raise ValueError("Dimensions must be positive integers.")

    # Check pixel budget
    if width * height > PIXEL_BUDGET:
        raise ValueError("Dimensions exceed the pixel budget.")

    return (width, height)