import logging

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)

# Define a hard limit for dimensions to address Denial of Service (Memory Exhaustion)
# This limit should be tuned based on the specific application's memory constraints.
MAX_DIMENSION = 100_000 

def check(width, height):
    """
    Validates image dimensions.
    
    Addresses:
    - DoS (Memory): Enforces MAX_DIMENSION.
    - DoS (CPU): Uses 'isinstance' to prevent execution of expensive custom __gt__ methods.
    - EoP/Spoofing: Uses 'isinstance' to ensure inputs are strictly 'int' and not custom objects.
    - Information Disclosure: Raises a generic ValueError without leaking raw input values.
    """
    
    # Strict type checking prevents EoP and Spoofing via custom objects/magic methods
    if not isinstance(width, int) or not isinstance(height, int):
        logger.warning("Invalid dimension type provided.")
        raise ValueError("Invalid dimensions.")

    # Check for positive integers and prevent DoS via excessively large values
    if not (0 < width <= MAX_DIMENSION and 0 < height <= MAX_DIMENSION):
        logger.warning("Dimension validation failed: out of bounds or non-positive.")
        raise ValueError("Invalid dimensions.")

    # Return a tuple of primitive integers to prevent Spoofing via mutable/dynamic objects
    return (width, height)