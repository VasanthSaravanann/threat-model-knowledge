import logging

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)

# Define hard limits to address Denial of Service (Memory Exhaustion)
# Adjust these constants based on the specific system's memory constraints
MAX_DIMENSION = 65535 

def check(width, height):
    """
    Validates image dimensions to prevent DoS and type-based bypasses.
    
    Addresses:
    - Spoofing/Tampering: Strict validation of input values.
    - Repudiation: Logs invalid attempts.
    - Information Disclosure: Generic error messages.
    - Denial of Service: Enforces upper bounds.
    - Elevation of Privilege: Strict type checking to prevent type-trick bypasses.
    """
    try:
        # Address Elevation of Privilege: Strict type checking
        # Prevents passing objects that might behave like ints but bypass logic
        if not isinstance(width, int) or not isinstance(height, int):
            raise TypeError("Dimensions must be integers")

        # Address Denial of Service: Bound check
        if width > MAX_DIMENSION or height > MAX_DIMENSION:
            raise ValueError("Dimensions exceed allowed limits")

        # Address Spoofing/Tampering: Positive integer validation
        if width <= 0 or height <= 0:
            raise ValueError("Dimensions must be positive")

        return (width, height)

    except (TypeError, ValueError) as e:
        # Address Repudiation: Log the failure for audit trails
        # Address Information Disclosure: Log the detail internally, but raise a generic error
        logger.warning(f"Invalid dimension attempt: {e}")
        raise ValueError("Invalid image dimensions") from None