import logging

# Configure logging to address Repudiation threat
logger = logging.getLogger(__name__)

# Define a hard limit to address Denial of Service (Memory Exhaustion)
# This prevents allocating buffers for dimensions that are physically impossible
MAX_DIMENSION = 100_000 

def check(width, height):
    """
    Validates image dimensions.
    
    Addresses:
    - DoS (Large Integers): Limits dimensions to MAX_DIMENSION.
    - DoS (CPU Exhaustion): Uses type() check to prevent executing malicious __gt__ or __int__ methods.
    - EoP/Spoofing: Uses strict type(x) is int to prevent custom object spoofing/arbitrary code execution.
    - Info Disclosure: Raises a generic error message to avoid leaking raw input/metadata.
    - Repudiation: Logs the event (in a real system, logs would include caller context).
    """
    try:
        # Strict type checking prevents Spoofing and Elevation of Privilege via custom objects
        if type(width) is not int or type(height) is not int:
            raise ValueError("Invalid dimension type")

        # Check bounds to prevent DoS (Memory Exhaustion) and ensure positivity
        if not (0 < width <= MAX_DIMENSION and 0 < height <= MAX_DIMENSION):
            raise ValueError("Dimensions out of allowed range")

        return (width, height)

    except ValueError as e:
        # Repudiation: Log the failure. 
        # In production, include identity/context. 
        # We do not log the raw 'width' or 'height' directly to prevent Info Disclosure/Log Injection.
        logger.warning("Validation failed: Invalid image dimensions provided.")
        
        # Information Disclosure: Raise a generic error instead of including raw input in the message
        raise ValueError("Invalid image dimensions") from None
    except Exception:
        # Catch-all to prevent unexpected crashes from leaking info
        logger.error("Unexpected error during dimension validation.")
        raise ValueError("Invalid image dimensions") from None