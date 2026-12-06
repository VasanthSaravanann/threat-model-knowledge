import logging

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)

# Define a hard limit to address Denial of Service (Memory Exhaustion)
# 100,000 x 100,000 is a common upper bound for many decoders
MAX_DIMENSION = 100000

def check(width, height):
    """
    Validates image dimensions.
    Addresses:
    - DoS (Large Integers): Enforces MAX_DIMENSION.
    - DoS (CPU/Expensive methods): Uses type() check to avoid calling __gt__ on custom objects.
    - EoP/Spoofing: Uses type() check to ensure inputs are strictly 'int' and not spoofed objects.
    - Information Disclosure: Raises generic error messages without echoing raw input.
    """
    
    # Strict type checking prevents Elevation of Privilege and Spoofing 
    # by ensuring no custom objects with malicious __gt__ or __int__ methods are used.
    if type(width) is not int or type(height) is not int:
        logger.warning("Invalid dimension type submitted.")
        raise ValueError("Invalid dimensions")

    # Check bounds to prevent DoS via memory exhaustion and handle negative values
    if 0 < width <= MAX_DIMENSION and 0 < height <= MAX_DIMENSION:
        return (width, height)
    
    # Log the failure for auditability (Repudiation)
    # We do not log the raw values themselves to prevent Information Disclosure
    logger.warning("Dimension validation failed: values out of range or non-positive.")
    
    # Raise generic error to prevent Information Disclosure
    raise ValueError("Invalid dimensions")