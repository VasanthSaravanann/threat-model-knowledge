MAXPIX = 40_000_000
def check(width, height):
    for v in (width, height):
        if isinstance(v, bool) or not isinstance(v, int):
            raise TypeError("dimensions must be int")
    if width <= 0 or height <= 0:
        raise ValueError("positive only")
    if width * height > MAXPIX:
        raise ValueError("too many pixels")
    return (width, height)
