import logging

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)

# Define hard limits to address Denial of Service (DoS)
# These limits prevent memory exhaustion during subsequent decoding
MAX_DIMENSION = 10000 

def check(width, height):
    """
    Validates image dimensions before decoding.
    Addresses threats: DoS, Elevation of Privilege, and Information Disclosure.
    """
    try:
        # Address Elevation of Privilege: 
        # Ensure inputs are strictly integers to prevent type-trick bypasses 
        # (e.g., passing booleans or floats that might pass simple > 0 checks)
        if not isinstance(width, int) or isinstance(width, bool):
            raise TypeError
        if not isinstance(height, int) or isinstance(height, bool):
            raise TypeError

        # Address DoS and Spoofing:
        # Validate that dimensions are positive and within safe operational limits
        if width <= 0 or height <= 0 or width > MAX_DIMENSION or height > MAX_DIMENSION:
            raise ValueError

        return (width, height)

    except (TypeError, ValueError) as e:
        # Address Repudiation: Log the invalid attempt
        logger.warning(f"Invalid dimension check attempted: width={width}, height={height}")
        
        # Address Information Disclosure: 
        # Raise a generic ValueError without leaking internal limit constants or stack traces
        raise ValueError("Invalid image dimensions provided.") from None