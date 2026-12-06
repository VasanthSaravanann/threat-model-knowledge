import re

def parse(expr):
    """
    Validates and parses a cron-style schedule string.
    Addresses security threats:
    - DoS: Limits input length to prevent memory exhaustion.
    - Spoofing/Tampering/EoP: Strict regex and range validation.
    - Info Disclosure: Generic error messages.
    """
    if not isinstance(expr, str):
        raise ValueError("Invalid input type")

    # Limit input length to prevent DoS (e.g., 100 characters is plenty for 5 cron fields)
    if len(expr) > 100:
        raise ValueError("Invalid expression")

    fields = expr.split()
    if len(fields) != 5:
        raise ValueError("Invalid expression")

    # Range definitions: (min, max)
    ranges = [
        (0, 59), # minute
        (0, 23), # hour
        (1, 31), # day of month
        (1, 12), # month
        (0, 6),   # day of week
    ]

    # Regex for valid characters in a field to prevent injection or malformed input
    # Allows: digits, *, ,, -, /
    field_pattern = re.compile(r'^[\d\*\,\-\/]+$')

    for i, field in enumerate(fields):
        if not field_pattern.match(field):
            raise ValueError("Invalid expression")

        # Basic validation for common cron symbols to ensure no "malicious" logic
        # This prevents complex patterns that could lead to EoP or bypasses
        try:
            # Check for empty components in comma-separated lists or ranges
            parts = field.split(',')
            for part in parts:
                if not part:
                    raise ValueError()
                
                if '/' in part:
                    step, val = part.split('/', 1)
                    if not step or not val: raise ValueError()
                    # Validate step is a positive integer
                    if not val.isdigit() or int(val) <= 0:
                        raise ValueError()
                    # Recurse check on the range part
                    check_range(step, ranges[i])
                elif '-' in part:
                    start, end = part.split('-', 1)
                    if not start or not end: raise ValueError()
                    check_range(start, ranges[i])
                    check_range(end, ranges[i])
                    if int(start) > int(end):
                        raise ValueError()
                elif part == '*':
                    pass
                else:
                    check_range(part, ranges[i])
        except (ValueError, IndexError):
            raise ValueError("Invalid expression")

    return fields

def check_range(val, r):
    if not val.isdigit():
        raise ValueError()
    num = int(val)
    if num < r[0] or num > r[1]:
        raise ValueError()