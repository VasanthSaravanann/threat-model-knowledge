import logging

# Configure logging to prevent repudiation by recording attempts
# In a production environment, this would include identity context
logger = logging.getLogger(__name__)

# Define a strict pixel budget to prevent DoS via memory exhaustion
MAX_PIXELS = 100_000_000  # Example: 100MP limit

def check(width, height):
    """
    Validates image dimensions before decoding to prevent DoS and memory exhaustion.
    Addresses:
    - Non-integer dimensions (Mechanism)
    - Zero/Negative dimensions (Mechanism)
    - Pixel budget overflow (Mechanism)
    - Information disclosure (by using generic error messages)
    """
    try:
        # Validate type strictly to prevent non-integer/float issues
        if not isinstance(width, int) or not isinstance(height, int):
            raise TypeError

        # Validate positivity
        if width <= 0 or height <= 0:
            raise ValueError

        # Validate pixel budget (DoS protection)
        if width * height > MAX_PIXELS:
            raise ValueError

        return (width, height)

    except (TypeError, ValueError) as e:
        # Log the error for auditability (Repudiation)
        # We do NOT log the raw input values directly to prevent Information Disclosure
        logger.error("Invalid image dimensions provided.")
        
        # Raise a generic error to prevent echoing payload (Information Disclosure)
        raise ValueError("Invalid dimensions") from None