import re

def parse(expr):
    """
    Parses a cron-style schedule string.
    Addresses security threats:
    - Spoofing (Unicode): Uses strict ASCII regex to prevent lookalike characters.
    - Tampering (Whitespace): Uses strict splitting and prevents unusual whitespace.
    - Denial of Service: Limits input length and prevents excessive field counts.
    - Information Disclosure: Uses generic error messages.
    - Elevation of Privilege: Returns only validated, sanitized strings.
    """
    if not isinstance(expr, str):
        raise ValueError("Invalid input type")

    # Limit input length to prevent DoS
    if len(expr) > 255:
        raise ValueError("Invalid expression")

    # Split by exactly one space to prevent tampering via unusual whitespace
    # and ensure exactly five fields.
    fields = expr.split(' ')
    if len(fields) != 5:
        raise ValueError("Invalid expression")

    # Regex for valid cron characters: digits, *, -, /, ,
    # This prevents Unicode spoofing by restricting to ASCII.
    cron_pattern = re.compile(r'^[0-9\*\-\,\/]+$')

    sanitized_fields = []
    for field in fields:
        # Check length of individual field to prevent DoS
        if len(field) > 32 or not cron_pattern.match(field):
            raise ValueError("Invalid expression")
        sanitized_fields.append(field)

    return sanitized_fields