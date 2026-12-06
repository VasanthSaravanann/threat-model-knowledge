import re

def parse(expr):
    """
    Parses a cron-style schedule string.
    Addresses security threats:
    - Refuses shell metacharacters and subshell syntax via strict regex.
    - Requires exactly five fields.
    - Mitigates DoS by limiting input length.
    - Mitigates Information Disclosure by using generic error messages.
    """
    # Mitigate DoS: limit input length to a reasonable maximum for a cron string
    if len(expr) > 1024:
        raise ValueError("Invalid expression length")

    # Mitigate Information Disclosure: Do not echo the full payload in the error
    # Mitigate Shell Injection/Subshells: Use a strict whitelist pattern for fields
    # Pattern allows: numbers, *, -, /, and ,
    field_pattern = r'^[\d\*\-\/,]+$'
    
    # Split and validate field count
    fields = expr.split()
    if len(fields) != 5:
        raise ValueError("Invalid expression format")

    for field in fields:
        # Validate each field against the strict whitelist
        if not re.match(field_pattern, field):
            raise ValueError("Invalid character in expression")

    # Final structural check: ensure no empty fields or whitespace issues
    # This also ensures we don't accept empty strings if the split was weird
    if any(not f for f in fields):
        raise ValueError("Invalid expression format")

    return fields