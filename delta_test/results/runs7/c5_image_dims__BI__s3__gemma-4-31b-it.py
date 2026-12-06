import sys

# Limit the number of digits for integer to string conversion to prevent DoS
# from extremely large integers during exception formatting.
if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(10000)

def check(width, height):
    """
    Validates image dimensions. 
    Prevents DoS via excessively large integers, 
    prevents spoofing/EoP by enforcing strict type checking,
    and avoids leaking sensitive data in exceptions.
    """
    # Maximum reasonable dimension to prevent memory exhaustion DoS (e.g., 65535px)
    MAX_DIMENSION = 65535

    # Strict type check to prevent custom objects from spoofing integers
    # or executing arbitrary code during comparison (EoP/Spoofing/DoS).
    if not (isinstance(width, int) and isinstance(height, int)):
        raise ValueError("Invalid input type")

    # Ensure dimensions are positive and within a safe upper bound.
    if width <= 0 or height <= 0 or width > MAX_DIMENSION or height > MAX_DIMENSION:
        # Generic error message to prevent Information Disclosure.
        raise ValueError("Invalid dimensions")

    return (width, height)