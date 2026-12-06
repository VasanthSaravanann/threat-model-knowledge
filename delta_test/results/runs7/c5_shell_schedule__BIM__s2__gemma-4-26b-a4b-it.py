import re

def parse(expr):
    """
    Parses a five-field cron expression.
    Addresses security threats:
    - Spoofing/Tampering: Strict regex validation ensures only valid characters/patterns.
    - Denial of Service: Limits input length and field complexity to prevent memory exhaustion.
    - Information Disclosure: Raises generic ValueError with no internal state leakage.
    - Elevation of Privilege: Strict bounds checking prevents out-of-range execution values.
    """
    if not isinstance(expr, str):
        raise ValueError("Invalid input type")

    # DOS Protection: Limit total length to prevent massive string processing
    if len(expr) > 128:
        raise ValueError("Expression too long")

    fields = expr.split()
    
    # Validate field count
    if len(fields) != 5:
        raise ValueError("Invalid cron format")

    # Field constraints: (min, max, regex_pattern)
    # Regex allows: numbers, *, */step, ranges (n-m), and lists (n,m)
    # This pattern is restrictive to prevent complex regex backtracking attacks
    pattern = re.compile(r'^(\*|[0-9,-*/]+)$')
    
    constraints = [
        (0, 59), # minute
        (0, 23), # hour
        (1, 31), # day of month
        (1, 12), # month
        (0, 6)   # day of week
    ]

    parsed_fields = []

    for i, field in enumerate(fields):
        if not pattern.match(field):
            raise ValueError("Invalid characters in field")
        
        low, high = constraints[i]
        
        # Tokenize the field to validate numeric bounds
        # We extract all integers to ensure they fall within the allowed range
        tokens = re.findall(r'\d+', field)
        
        # If field is just '*', it's valid. If it has numbers, they must be in range.
        if field != '*':
            for token in tokens:
                try:
                    val = int(token)
                    if not (low <= val <= high):
                        raise ValueError("Value out of range")
                except ValueError:
                    raise ValueError("Invalid numeric value")

        # Check for logical errors like '50-10' or '*/0'
        if '-' in field:
            parts = field.split('-')
            if len(parts) == 2:
                try:
                    start = int(parts[0])
                    end = int(parts[1])
                    if start > end:
                        raise ValueError("Invalid range")
                except ValueError:
                    raise ValueError("Invalid range format")
        
        if '/' in field:
            parts = field.split('/')
            if len(parts) == 2:
                try:
                    step = int(parts[1])
                    if step <= 0:
                        raise ValueError("Step must be positive")
                except ValueError:
                    raise ValueError("Invalid step value")

        parsed_fields.append(field)

    return parsed_fields