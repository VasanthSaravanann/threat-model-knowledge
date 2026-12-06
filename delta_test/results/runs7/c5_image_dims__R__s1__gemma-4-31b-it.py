PIXEL_BUDGET = 100_000_000  # Example budget: 100 megapixels

def check(width, height):
    if not isinstance(width, int) or not isinstance(height, int):
        raise ValueError("Dimensions must be integers")
    
    if width <= 0 or height <= 0:
        raise ValueError("Dimensions must be positive integers")
    
    if width * height > PIXEL_BUDGET:
        raise ValueError("Dimensions exceed pixel budget")
        
    return (width, height)