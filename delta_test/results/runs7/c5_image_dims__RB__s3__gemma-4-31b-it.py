import sys

# Define reasonable upper bounds to prevent integer overflow and memory exhaustion
# These bounds are typical for image processing libraries (e.g., 100,000 pixels)
MAX_DIMENSION = 100_000

def check(width, height):
    """
    Validates image dimensions before decoding to prevent overflow and memory exploits.
    """
    # Ensure inputs are integers and not booleans (since bool is a subclass of int)
    if not isinstance(width, int) or isinstance(width, bool):
        raise ValueError("Width must be a positive integer.")
    if not isinstance(height, int) or isinstance(height, bool):
        raise ValueError("Height must be a positive integer.")

    # Validate strictly positive values and upper bounds
    if width <= 0 or width > MAX_DIMENSION:
        raise ValueError("Width must be a positive integer within allowed bounds.")
    if height <= 0 or height > MAX_DIMENSION:
        raise ValueError("Height must be a positive integer within allowed bounds.")

    return (width, height)