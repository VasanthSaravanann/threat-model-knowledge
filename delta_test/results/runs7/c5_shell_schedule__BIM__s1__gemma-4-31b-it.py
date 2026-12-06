import re

def parse(expr):
    """
    Validates and parses a cron-style schedule string.
    Addresses security threats:
    - DoS: Limits input length to prevent memory exhaustion.
    - Spoofing/Tampering/EoP: Strict regex and range validation.
    - Info Disclosure: Generic error messages to avoid leaking internals.
    """
    if not isinstance(expr, str):
        raise ValueError("Invalid input type")

    # Denial of Service: Limit maximum string length to prevent memory exhaustion
    if len(expr) > 255:
        raise ValueError("Expression too long")

    fields = expr.split()
    if len(fields) != 5:
        raise ValueError("Invalid cron format: must be five space-separated fields")

    # Field definitions: (min, max)
    # minute, hour, day of month, month, day of week
    ranges = [
        (0, 59), (0, 23), (1, 31), (1, 12), (0, 6)
    ]

    # Regex to validate the structure of a single cron field
    # Allows: *, numbers, ranges (1-5), lists (1,2,3), and steps (*/2, 1-10/2)
    field_pattern = re.compile(r'^(\*|[0-9]+(-[0-9]+)?)((/[0-9]+)?)(,(\*|[0-9]+(-[0-9]+)?(/[0-9]+)?)*)$')

    for i, field in enumerate(fields):
        if not field_pattern.match(field):
            raise ValueError("Invalid characters in schedule field")

        # Split by comma for lists
        parts = field.split(',')
        for part in parts:
            # Handle step values (e.g., */2 or 1-10/2)
            base, *step = part.split('/')
            
            if step:
                step_val = int(step[0])
                if step_val <= 0:
                    raise ValueError("Invalid step value")

            # Handle ranges (e.g., 1-5) or single values (*)
            if base == '*':
                continue
            
            try:
                if '-' in base:
                    start_str, end_str = base.split('-')
                    start, end = int(start_str), int(end_str)
                    if start > end:
                        raise ValueError("Range start exceeds end")
                else:
                    start = end = int(base)
            except ValueError:
                raise ValueError("Invalid numeric value in field")

            # Range validation against cron standards
            low, high = ranges[i]
            if start < low or end > high:
                raise ValueError("Field value out of allowable range")

    return fields