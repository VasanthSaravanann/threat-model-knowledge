def check(width, height):
    if not isinstance(width, int) or not isinstance(height, int):
        raise ValueError("Dimensions must be integers.")
    if width <= 0 or height <= 0:
        raise ValueError("Dimensions must be positive integers.")
    return (width, height)