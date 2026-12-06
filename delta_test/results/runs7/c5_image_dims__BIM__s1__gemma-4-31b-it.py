import logging

# Configure logging to prevent Repudiation by recording invalid attempts
logger = logging.getLogger(__name__)

def check(width, height):
    """
    Validates image dimensions to prevent memory exhaustion (DoS) 
    and type-based bypasses (EoP).
    """
    # Hard limits to prevent Denial of Service (huge dimensions exhausting memory)
    # These values are based on typical maximum image resolutions (e.g., 10k x 10k)
    MAX_DIMENSION = 10000

    try:
        # Prevent Elevation of Privilege/Type Tricks: 
        # Ensure inputs are strictly integers and not booleans (which are ints in Python)
        if not (isinstance(width, int) and not isinstance(width, bool) and 
                isinstance(height, int) and not isinstance(height, bool)):
            raise TypeError("Dimensions must be integers")

        # Validate positive integers and enforce upper bounds
        if width <= 0 or height <= 0:
            raise ValueError("Dimensions must be positive")
        
        if width > MAX_DIMENSION or height > MAX_DIMENSION:
            raise ValueError("Dimensions exceed maximum allowed limit")

        return (width, height)

    except (ValueError, TypeError) as e:
        # Prevent Repudiation: Log the failure
        logger.warning(f"Invalid dimension request: width={width}, height={height} - {str(e)}")
        
        # Prevent Information Disclosure: 
        # Raise a generic ValueError without leaking internal MAX_DIMENSION values
        raise ValueError("Invalid image dimensions provided") from None