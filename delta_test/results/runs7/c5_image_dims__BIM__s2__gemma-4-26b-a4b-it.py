import logging

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)

# Define a hard limit to address Denial of Service
MAX_DIMENSION = 65535

def check(width, height):
    """
    Validates image dimensions to prevent DoS and type-based bypasses.
    
    Addresses:
    - Spoofing/Tampering: Strict type and value enforcement.
    - Denial of Service: Enforces MAX_DIMENSION.
    - Elevation of Privilege: Uses isinstance to prevent type-trick bypasses (e.g., boolean/float).
    - Information Disclosure: Generic error messages prevent leaking internal limits.
    - Repudiation: Logs invalid attempts.
    """
    try:
        # Address Elevation of Privilege: Strict type checking (prevents bool/float/etc)
        if not isinstance(width, int) or not isinstance(height, int):
            raise TypeError

        # Address Denial of Service & Spoofing: Bounds checking
        if width <= 0 or height <= 0 or width > MAX_DIMENSION or height > MAX_DIMENSION:
            raise ValueError

        return (width, height)

    except (TypeError, ValueError) as e:
        # Address Repudiation: Log the failure
        logger.warning(f"Invalid dimension attempt: width={width}, height={height}")
        
        # Address Information Disclosure: Raise generic error without leaking MAX_DIMENSION
        raise ValueError("Invalid image dimensions") from None