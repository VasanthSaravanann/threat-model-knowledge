def check(width, height):
    if not isinstance(width, int) or not isinstance(height, int):
        raise ValueError("Invalid dimension type")
    
    if width <= 0 or height <= 0:
        raise ValueError("Invalid dimension value")

    # Mitigation for DoS: Enforce a reasonable upper bound to prevent memory exhaustion
    # 65535 is a common limit for many image decoders/formats
    MAX_DIMENSION = 65535
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError("Dimension exceeds limit")

    return (width, height)