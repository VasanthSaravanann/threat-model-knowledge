import re

def parse(expr):
    """
    Parses and validates a cron-style schedule string.
    Addresses threat model:
    - Unicode/Lookalike: Strictly validates against ASCII digits, stars, commas, hyphens, and slashes.
    - DoS: Limits input length to prevent memory/CPU exhaustion.
    - Tampering/Whitespace: Uses strict space-splitting and rejects non-standard whitespace.
    - Info Disclosure: Provides generic ValueError messages.
    - Elevation of Privilege: Returns a list of sanitized, validated strings.
    """
    if not isinstance(expr, str):
        raise ValueError("Invalid input type")

    # DoS mitigation: limit total length of the expression
    if len(expr) > 255:
        raise ValueError("Invalid expression")

    # Tampering/Spoofing mitigation: Ensure no invisible/Unicode characters
    # Only allow ASCII characters: 0-9, *, -, /, , and space
    if not re.fullmatch(r'[0-9\*\-\/, ]+', expr):
        raise ValueError("Invalid expression")

    # Tampering mitigation: Use split(' ') instead of split() to avoid 
    # treating tabs or multiple spaces as single delimiters
    fields = expr.split(' ')
    
    if len(fields) != 5:
        raise ValueError("Invalid expression")

    # Validation ranges for cron fields
    # minute, hour, day of month, month, day of week
    ranges = [
        (0, 59), # minute
        (0, 23), # hour
        (1, 31), # day of month
        (1, 12), # month
        (0, 6),  # day of week (0-6)
    ]

    for i in range(5):
        field = fields[i]
        if not field:
            raise ValueError("Invalid expression")
        
        # Validate field syntax: allows '*', '1-5', '*/2', '1,2,3'
        # This regex ensures no malicious characters or unexpected patterns
        if not re.fullmatch(r'^(\*|[0-9]+(-[0-9]+)?)((/[0-9]+)?)(,\s*(\*|[0-9]+(-[0-9]+)?)(/[0-9]+)?)*$', field):
            raise ValueError("Invalid expression")

        # Validate numeric bounds within the field
        # Extract all numbers to ensure they fit within the cron range
        numbers = re.findall(r'\d+', field)
        for num_str in numbers:
            num = int(num_str)
            if num < ranges[i][0] or num > ranges[i][1]:
                raise ValueError("Invalid expression")

    # Return a new list of sanitized strings to prevent tampering with original input
    return [f for f in fields]