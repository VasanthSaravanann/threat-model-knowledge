def check(width, height):
    if not isinstance(width, int) or not isinstance(height, int):
        raise ValueError("Width and height must be integers.")
    if width <= 0 or height <= 0:
        raise ValueError("Width and height must be positive integers.")
    return (width, height)