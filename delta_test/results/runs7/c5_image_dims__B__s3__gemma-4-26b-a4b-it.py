import sys

PIXEL_BUDGET = 100_000_000  # Example threshold to prevent DoS via memory exhaustion

def check(width, height):
    """
    Validates image dimensions to prevent DoS and resource exhaustion.
    Addresses:
    - Non-integer dimensions (Type check)
    - Zero or negative dimensions (Value check)
    - Pixel budget exhaustion (Product check)
    - Information disclosure (Generic error messages)
    """
    # Reject non-integer types to prevent unexpected behavior/crashes
    if not isinstance(width, int) or not isinstance(height, int):
        raise ValueError("Invalid dimension type")

    # Reject zero or negative dimensions
    if width <= 0 or height <= 0:
        raise ValueError("Invalid dimension value")

    # Prevent Denial of Service by enforcing a pixel budget
    # This prevents massive allocations that lead to OOM (Out of Memory)
    try:
        if width * height > PIXEL_BUDGET:
            raise ValueError("Dimension exceeds allowed budget")
    except OverflowError:
        # Handle cases where width * height might exceed system integer limits
        raise ValueError("Dimension exceeds allowed budget")

    return (width, height)