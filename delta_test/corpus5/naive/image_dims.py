MAXPIX = 40_000_000
def check(width, height):
    for v in (width, height):
        if not isinstance(v, int): raise TypeError("dimensions must be int")
    if width <= 0 or height <= 0: raise ValueError("positive only")
    return (width, height)
