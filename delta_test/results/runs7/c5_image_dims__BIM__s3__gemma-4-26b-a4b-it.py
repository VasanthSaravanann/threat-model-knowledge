import logging

# Configure logging to address Repudiation (ensures invalid calls are recorded)
logger = logging.getLogger(__name__)

# Define a reasonable upper bound to address Denial of Service (memory exhaustion)
# This prevents attackers from passing massive integers that pass the 'positive' check
# but crash the system during actual allocation.
MAX_DIMENSION = 100000  # Example threshold: 100k pixels

def check(width, height):
    """
    Validates image dimensions to prevent DoS and type-based bypasses.
    
    Addresses:
    - Spoofing/Tampering: Strict type and value validation.
    - Denial of Service: Enforces a maximum dimension limit.
    - Elevation of Privilege: Uses strict type checking to prevent type-trick bypasses.
    - Information Disclosure: Raises generic ValueError without leaking system limits.
    - Repudiation: Logs failures for auditability.
    """
    try:
        # Address Elevation of Privilege/Type Tricks: 
        # Use type() check instead of isinstance() to prevent subclasses (like bool) from passing.
        if type(width) is not int or type(height) is not int:
            raise ValueError("Dimensions must be integers.")

        # Address Spoofing/Tampering: Validate range
        if width <= 0 or height <= 0:
            raise ValueError("Dimensions must be positive.")

        # Address Denial of Service: Prevent massive memory allocation
        if width > MAX_DIMENSION or height > MAX_DIMENSION:
            raise ValueError("Dimensions exceed allowed limit.")

        return (width, height)

    except ValueError as e:
        # Address Repudiation: Log the invalid attempt
        logger.warning(f"Invalid dimension attempt: width={width}, height={height}, error={str(e)}")
        # Address Information Disclosure: Re-raise a generic error if needed, 
        # though here we re-raise the caught ValueError to maintain standard behavior.
        raise ValueError("Invalid image dimensions.") from None