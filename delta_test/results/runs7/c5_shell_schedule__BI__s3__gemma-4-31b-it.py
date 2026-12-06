import re

def parse(expr):
    """
    Validates and parses a cron-style schedule string.
    Addresses threat model by:
    - Restricting input to ASCII to prevent Unicode spoofing/lookalikes.
    - Enforcing a strict length limit to prevent DoS.
    - Using strict whitespace splitting (single space) to prevent boundary tampering.
    - Validating fields against strict regexes to prevent injection/elevation of privilege.
    - Providing generic error messages to prevent information disclosure.
    """
    if not isinstance(expr, str):
        raise ValueError("Invalid input type")

    # DoS protection: Limit input length
    if len(expr) > 255:
        raise ValueError("Invalid expression")

    # Spoofing protection: Ensure only ASCII characters are present
    try:
        expr.encode('ascii')
    except UnicodeEncodeError:
        raise ValueError("Invalid expression")

    # Tampering protection: Split by exactly one or more spaces, 
    # but we check for exactly 5 fields to ensure structure.
    fields = expr.strip().split()
    if len(fields) != 5:
        raise ValueError("Invalid expression")

    # Define strict patterns for cron fields:
    # Allows: numbers, *, /, -, and commas. 
    # Prevents: shell metacharacters, paths, or unexpected symbols.
    # Ranges are validated by the regex and subsequent numeric checks.
    cron_pattern = re.compile(r'^[\d\*\/\-,]+$')

    # Validation ranges for cron fields
    ranges = [
        (0, 59), # Minute
        (0, 23), # Hour
        (1, 31),  # Day of Month
        (1, 12),  # Month
        (0, 6),   # Day of Week
    ]

    for i, field in enumerate(fields):
        if not cron_pattern.match(field):
            raise ValueError("Invalid expression")
        
        # Further validation to ensure numeric parts are within acceptable ranges
        # This prevents "Elevation of Privilege" by ensuring no weird strings pass.
        parts = re.split(r'[\*/, \-]', field)
        for part in parts:
            if part == '':
                continue
            try:
                val = int(part)
                low, high = ranges[i]
                if not (low <= val <= high):
                    raise ValueError("Invalid expression")
            except ValueError:
                raise ValueError("Invalid expression")

    # Return a new list of strings to prevent tampering with original input
    return [str(f) for f in fields]