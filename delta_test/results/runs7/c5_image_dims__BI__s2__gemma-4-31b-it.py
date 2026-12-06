import sys

# Set a limit for integer string conversion to prevent DoS via extremely large numbers
if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(4300)

def check(width, height):
    """
    Validates image dimensions.
    Addresses security threats by:
    - Ensuring inputs are strictly of type int (prevents spoofing/custom object execution).
    - Enforcing a reasonable upper bound (prevents memory exhaustion DoS).
    - Providing generic error messages (prevents information disclosure).
    """
    # Hard upper limit to prevent memory exhaustion in downstream decoders
    # 100,000 pixels is generally safe for most systems; adjust based on requirements.
    MAX_DIMENSION = 100000

    try:
        # Strict type check prevents custom objects with malicious __gt__ or __int__ methods
        if not isinstance(width, int) or not isinstance(height, int):
            raise ValueError("Invalid input type")

        # Boolean is a subclass of int in Python, but not a valid dimension
        if isinstance(width, bool) or isinstance(height, bool):
            raise ValueError("Invalid input type")

        if width <= 0 or height <= 0:
            raise ValueError("Dimensions must be positive")

        if width > MAX_DIMENSION or height > MAX_DIMENSION:
            raise ValueError("Dimensions exceed maximum allowed limit")

        return (width, height)

    except ValueError:
        # Re-raise a generic ValueError without echoing the raw input values
        # to prevent Information Disclosure via the exception message.
        raise ValueError("Invalid image dimensions provided") from None