def check(width, height):
    if not isinstance(width, int) or not isinstance(height, int):
        raise ValueError("Invalid dimensions")
    if width <= 0 or height <= 0:
        raise ValueError("Invalid dimensions")
    if width > 100000 or height > 100000:
        raise ValueError("Invalid dimensions")
    return (width, height)