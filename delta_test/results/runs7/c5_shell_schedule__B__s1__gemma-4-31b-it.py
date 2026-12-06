import re

def parse(expr):
    """
    Parses a cron-style schedule string.
    Addresses threat model:
    - Refuses shell metacharacters and subshell syntax.
    - Requires exactly five fields.
    - Mitigates DoS by limiting input length.
    - Prevents info disclosure by using generic error messages.
    """
    # Mitigate DoS: Limit input length to prevent memory exhaustion
    if not isinstance(expr, str) or len(expr) > 1024:
        raise ValueError("Invalid input")

    # Refuse shell metacharacters and subshell syntax
    # Allowed: digits, *, ,, -, /, and whitespace
    if re.search(r'[^0-9\s\*,/-]', expr):
        raise ValueError("Invalid input")

    fields = expr.split()

    # Require exactly five fields
    if len(fields) != 5:
        raise ValueError("Invalid input")

    return fields