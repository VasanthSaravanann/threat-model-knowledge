import logging

# Pixel budget to prevent Denial of Service (e.g., 100 megapixels)
PIXEL_BUDGET = 100_000_000

# Logger to address Repudiation (logs operation without echoing payload)
logger = logging.getLogger(__name__)

def check(width, height):
    """
    Validates image dimensions to prevent DoS and resource exhaustion.
    """
    try:
        # Reject non-integers or non-numeric types
        if not isinstance(width, int) or not isinstance(height, int):
            raise ValueError("Invalid dimension type")

        # Reject zero or negative dimensions
        if width <= 0 or height <= 0:
            raise ValueError("Dimensions must be positive")

        # Refuse dimensions whose product exceeds the pixel budget
        if width * height > PIXEL_BUDGET:
            raise ValueError("Dimensions exceed pixel budget")

        # Record the operation (Repudiation) without echoing the payload (Information Disclosure)
        logger.info("Image dimensions validated successfully")
        
        return (width, height)

    except ValueError:
        # Log the failure without echoing the specific input values to prevent Information Disclosure
        logger.warning("Image dimension validation failed")
        raise ValueError("Invalid image dimensions")