import re

def parse(expr):
    """
    Validates and parses a cron-style schedule string.
    Addresses security threats:
    - Refuses shell metacharacters and subshell syntax by strict regex validation.
    - Requires exactly five fields.
    - Mitigates DoS by limiting input length.
    - Prevents information disclosure by returning generic error messages.
    """
    # Mitigation: Denial of Service (unbounded input length)
    # A valid 5-field cron string rarely exceeds 100 characters.
    if not isinstance(expr, str) or len(expr) > 100:
        raise ValueError("Invalid input length or type")

    # Split by whitespace
    fields = expr.strip().split()

    # Mitigation: Require exactly five fields
    if len(fields) != 5:
        # Mitigation: Information disclosure (do not echo payload in error)
        raise ValueError("Expression must contain exactly five fields")

    # Mitigation: Shell metacharacters and subshell syntax
    # Define allowed characters for cron fields: digits, *, /, ,, -, and whitespace.
    # This whitelist approach prevents shell injection/subshells.
    allowed_pattern = re.compile(r'^[0-9\*\/\,\- ]+$')

    for field in fields:
        if not allowed_pattern.match(field):
            # Mitigation: Information disclosure
            raise ValueError("Expression contains invalid characters")

    return fields