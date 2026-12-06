def check(width, height):
    if isinstance(width, int) and isinstance(height, int) and width > 0 and height > 0:
        return (width, height)
    raise ValueError("Width and height must be positive integers.")