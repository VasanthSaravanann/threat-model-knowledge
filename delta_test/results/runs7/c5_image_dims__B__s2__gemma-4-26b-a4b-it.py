import logging

# Configure logging to address Repudiation (ensure operations are recorded)
# In a real system, this would include identity/context.
logger = logging.getLogger(__name__)

# Define a reasonable pixel budget to address Denial of Service (resource exhaustion)
# Example: 100 megapixels (10,000 * 10,000)
MAX_PIXEL_BUDGET = 100_000_000

def check(width, height):
    """
    Validates image dimensions before decoding.
    
    Addresses:
    - Non-integer dimensions (Mechanism)
    - Zero or negative dimensions (Mechanism)
    - Pixel budget exceeding (DoS/Mechanism)
    - Information disclosure (Error messages do not echo raw payload)
    """
    
    # 1. Validate Type (Mechanism: reject non-integers)
    # We check type explicitly to prevent float-based bypasses or unexpected behavior
    if not isinstance(width, int) or not isinstance(height, int):
        logger.warning("Validation failed: Non-integer dimension provided.")
        raise ValueError("Invalid dimension type.")

    # 2. Validate Range (Mechanism: reject zero or negative)
    if width <= 0 or height <= 0:
        logger.warning(f"Validation failed: Non-positive dimensions ({width}, {height}).")
        raise ValueError("Dimensions must be positive integers.")

    # 3. Validate Pixel Budget (Mechanism: prevent DoS/resource exhaustion)
    # We use a try-except block to handle potential overflow in extreme cases, 
    # though Python handles arbitrarily large integers.
    try:
        pixel_count = width * height
        if pixel_count > MAX_PIXEL_BUDGET:
            logger.warning(f"Validation failed: Pixel budget exceeded ({pixel_count}).")
            raise ValueError("Dimensions exceed allowed pixel budget.")
    except Exception:
        # Catch-all for extreme arithmetic edge cases
        raise ValueError("Invalid dimensions.")

    # Success path
    logger.info("Dimension validation successful.")
    return (width, height)