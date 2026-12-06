import re

def parse(expr):
    """
    Validates and parses a cron-style schedule string.
    Addresses threat model by:
    - Restricting input to ASCII to prevent Unicode spoofing/lookalikes.
    - Enforcing a strict length limit to prevent DoS.
    - Using a strict whitespace-only split to prevent boundary tampering.
    - Validating fields against a strict regex to prevent injection/privilege escalation.
    - Using generic error messages to prevent information disclosure.
    """
    if not isinstance(expr, str):
        raise ValueError("Invalid input type")

    # DoS prevention: Limit total length of expression
    if len(expr) > 255:
        raise ValueError("Invalid expression")

    # Unicode spoofing prevention: Ensure only ASCII characters
    if not expr.isascii():
        raise ValueError("Invalid expression")

    # Tampering prevention: Split by exactly one or more spaces, 
    # ignoring leading/trailing whitespace to ensure consistent field boundaries.
    fields = expr.strip().split()

    if len(fields) != 5:
        raise ValueError("Invalid expression")

    # Define strict patterns for cron fields to prevent injection/privilege escalation.
    # Supports: *, numbers, ranges (1-5), lists (1,2,3), and steps (*/2, 1-5/2)
    # Only allows digits, stars, commas, hyphens, and slashes.
    cron_pattern = re.compile(r'^(\*|[0-9]+(,[0-9]+)*|([0-9]+-[0-9]+)(,[0-9]+-[0-9]+)*)(\/[0-9]+)?$')

    for field in fields:
        if not cron_pattern.match(field):
            # Information disclosure prevention: Generic error message
            raise ValueError("Invalid expression")

    return fields