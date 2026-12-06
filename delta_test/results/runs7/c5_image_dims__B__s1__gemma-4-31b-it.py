import logging

# Pixel budget to prevent DoS via memory exhaustion
PIXEL_BUDGET = 100_000_000 

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)

def check(width, height):
    """
    Validates image dimensions before decoding.
    """
    try:
        # Reject non-integer dimensions
        if not isinstance(width, int) or not isinstance(height, int):
            raise ValueError("Dimensions must be integers")

        # Reject zero or negative dimensions
        if width <= 0 or height <= 0:
            raise ValueError("Dimensions must be positive")

        # Refuse dimensions whose product exceeds the pixel budget
        if width * height > PIXEL_BUDGET:
            raise ValueError("Dimensions exceed pixel budget")

        return (width, height)

    except ValueError as e:
        # Address Information Disclosure: 
        # Log the specific error internally, but raise a generic message 
        # to avoid echoing potentially malicious payload data.
        logger.error(f"Validation failed: {str(e)}")
        raise ValueError("Invalid image dimensions") from None