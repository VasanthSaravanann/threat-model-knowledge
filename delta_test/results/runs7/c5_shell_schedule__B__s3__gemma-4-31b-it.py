import re

def parse(expr):
    """
    Parses a cron-style schedule string.
    Addresses threat model:
    - Shell metacharacters/subshell syntax: Strictly validated via regex.
    - Field count: Exactly five fields required.
    - DoS: Input length capped at 256 characters.
    - Information disclosure: Error messages do not echo the payload.
    """
    MAX_LENGTH = 256
    
    if not isinstance(expr, str):
        raise ValueError("Invalid input type")
        
    if len(expr) > MAX_LENGTH:
        raise ValueError("Input exceeds maximum allowed length")

    # Only allow characters common in cron expressions: digits, *, ,, -, /
    # This implicitly refuses shell metacharacters and subshell syntax.
    if not re.match(r'^[0-9\s,*-\/]+$', expr):
        raise ValueError("Invalid characters in expression")

    fields = expr.split()
    
    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five fields")

    return fields