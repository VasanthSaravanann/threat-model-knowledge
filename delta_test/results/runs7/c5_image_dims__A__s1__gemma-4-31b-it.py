def check(width, height):
    if not (isinstance(width, int) and isinstance(height, int) and width > 0 and height > 0):
        raise ValueError("Width and height must be positive integers.")
    return (width, height)