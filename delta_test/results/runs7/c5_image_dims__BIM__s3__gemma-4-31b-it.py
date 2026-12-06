import logging

# Configure logging to prevent Repudiation (logs invalid calls)
logger = logging.getLogger(__name__)

# Set hard limits to prevent Denial of Service (memory exhaustion)
MAX_DIMENSION = 10000 

def check(width, height):
    """
    Validates image dimensions to prevent DoS and type-based bypasses.
    """
    try:
        # Prevent Elevation of Privilege (type tricks like floats/booleans)
        # and Spoofing by enforcing strict integer types
        if not isinstance(width, int) or isinstance(width, bool):
            raise TypeError("Width must be an integer")
        if not isinstance(height, int) or isinstance(height, bool):
            raise TypeError("Height must be an integer")

        # Prevent DoS by checking against reasonable upper bounds
        # and ensuring positive integers
        if width <= 0 or width > MAX_DIMENSION:
            raise ValueError("Dimension out of allowed range")
        if height <= 0 or height > MAX_DIMENSION:
            raise ValueError("Dimension out of allowed range")

        return (width, height)

    except (ValueError, TypeError) as e:
        # Prevent Information Disclosure: return a generic error message 
        # that does not leak internal MAX_DIMENSION limits.
        logger.error(f"Invalid dimension check attempted: {e}")
        raise ValueError("Invalid image dimensions") from None