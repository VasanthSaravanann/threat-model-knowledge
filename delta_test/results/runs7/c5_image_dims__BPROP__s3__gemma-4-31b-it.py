def check(width, height):
    if not isinstance(width, int) or not isinstance(height, int):
        raise ValueError("Invalid input type")
    if width <= 0 or height <= 0:
        raise ValueError("Invalid dimension value")
    
    # Prevent DoS by limiting maximum dimensions to a reasonable upper bound
    # (e.g., 65535 for standard image formats or a specific memory-safe limit)
    MAX_DIM = 65535
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError("Dimension exceeds limit")
        
    return (width, height)