import sys

# Limit integer string conversion to prevent DoS via extremely large numbers
if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(4300)

def check(width, height):
    """
    Validates image dimensions.
    
    Addresses threats by:
    - Ensuring inputs are strictly of type int to prevent custom object spoofing/CPU DoS.
    - Implementing a hard upper bound (MAX_DIM) to prevent memory exhaustion DoS.
    - Using generic error messages to prevent Information Disclosure.
    """
    # Hard limit to prevent memory exhaustion in downstream decoders (e.g., 65535)
    MAX_DIM = 65535

    try:
        # Strict type check prevents custom objects with malicious __gt__ or __int__ methods
        if not isinstance(width, int) or not isinstance(height, int):
            raise TypeError

        # Validate positive integers within a safe operational range
        if not (0 < width <= MAX_DIM and 0 < height <= MAX_DIM):
            raise ValueError

    except (TypeError, ValueError):
        # Raise a generic ValueError without echoing raw input to prevent Information Disclosure
        raise ValueError("Invalid image dimensions provided.")

    return (width, height)