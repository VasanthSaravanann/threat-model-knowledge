import logging

# Configuration for the pixel budget to prevent DoS (Memory exhaustion)
PIXEL_BUDGET = 100_000_000  # Example: 100MP limit

# Setup logging to address Repudiation
logger = logging.getLogger(__name__)

def check(width, height):
    """
    Validates image dimensions before decoding.
    Addresses threats:
    - Non-integer dimensions: Type check.
    - Zero or negative dimensions: Value check.
    - Pixel budget: Product check.
    - Information disclosure: Generic error messages.
    """
    try:
        # Reject non-integer dimensions
        if not isinstance(width, int) or not isinstance(height, int):
            raise ValueError("Invalid dimension type")

        # Reject zero or negative dimensions
        if width <= 0 or height <= 0:
            raise ValueError("Dimensions must be positive")

        # Refuse dimensions whose product exceeds the pixel budget
        if width * height > PIXEL_BUDGET:
            raise ValueError("Dimensions exceed pixel budget")

        return (width, height)

    except ValueError as e:
        # Log the event with the error for audit (Repudiation)
        # Note: In a real system, logger.info would include the calling identity/session ID
        logger.error(f"Dimension validation failed: {str(e)}")
        
        # Raise a generic ValueError to prevent echoing raw payload (Information Disclosure)
        raise ValueError("Invalid image dimensions provided") from None