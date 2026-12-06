import re

def parse(expr):
    """
    Parses a five-field cron-style schedule string.
    Validates structure and field content to prevent shell injection and resource exhaustion.
    """
    if not isinstance(expr, str):
        raise ValueError("Expression must be a string")

    # Strict validation of input to prevent shell metacharacters/subshells/excessive length
    # Only allow characters common in cron: digits, *, -, /, ,, and whitespace.
    # This mitigates Tampering, Spoofing, Information Disclosure, and DoS.
    if len(expr) > 255:
        raise ValueError("Expression too long")

    if not re.match(r'^[0-9\*\/\,\- ]+$', expr):
        raise ValueError("Invalid characters in expression")

    fields = expr.split()

    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five fields")

    # Define regex for a single cron field to ensure no subshell or injection bypasses
    # Pattern: sequences of (digits, *, /, -, or ,)
    field_pattern = re.compile(r'^[\d\*\/\,\-]+$')

    for field in fields:
        if not field_pattern.match(field):
            raise ValueError("Invalid field format")

    return fields