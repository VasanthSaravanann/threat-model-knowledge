import re

def parse(expr):
    """
    Parses and validates a cron-style schedule string.
    Addresses threat model:
    - DoS: Limits input length to prevent memory exhaustion.
    - Tampering/Spoofing: Strict regex and range validation.
    - Information Disclosure: Generic error messages.
    """
    if not isinstance(expr, str):
        raise ValueError("Invalid input type")

    # DoS mitigation: Limit input size to 256 characters
    if len(expr) > 256:
        raise ValueError("Expression too long")

    fields = expr.strip().split()
    if len(fields) != 5:
        raise ValueError("Invalid cron format: exactly five fields required")

    # Field definitions: (min, max)
    # Minute, Hour, Day of Month, Month, Day of Week
    limits = [
        (0, 59), (0, 23), (1, 31), (1, 12), (0, 6)
    ]

    for i, field in enumerate(fields):
        if not field:
            raise ValueError("Empty field detected")
        
        # Validate characters to prevent injection or unexpected behavior
        if not re.fullmatch(r'[*0-9,/-]+', field):
            raise ValueError("Invalid characters in field")

        # Simplified validation for common cron patterns: *, *, 1-5, 1,2,3, */5
        # This ensures the field adheres to numeric constraints
        try:
            # Handle wildcards and ranges
            if field == '*':
                continue
            
            # Check for comma-separated lists
            parts = field.split(',')
            for part in parts:
                if not part:
                    raise ValueError("Empty list element")
                
                # Handle ranges (e.g., 1-5)
                if '-' in part:
                    range_parts = part.split('-')
                    if len(range_parts) != 2:
                        raise ValueError("Invalid range")
                    start, end = map(int, range_parts)
                    if start < limits[i][0] or end > limits[i][1] or start > end:
                        raise ValueError("Range out of bounds")
                # Handle steps (e.g., */5 or 1-10/2)
                elif '/' in part:
                    step_parts = part.split('/')
                    if len(step_parts) != 2:
                        raise ValueError("Invalid step")
                    
                    # Validate the base part (before /)
                    base = step_parts[0]
                    if base == '*':
                        pass
                    elif '-' in base:
                        range_parts = base.split('-')
                        start, end = map(int, range_parts)
                        if start < limits[i][0] or end > limits[i][1] or start > end:
                            raise ValueError("Range out of bounds")
                    else:
                        val = int(base)
                        if val < limits[i][0] or val > limits[i][1]:
                            raise ValueError("Value out of bounds")
                    
                    # Validate the step (after /)
                    step = int(step_parts[1])
                    if step <= 0:
                        raise ValueError("Step must be positive")
                else:
                    val = int(part)
                    if val < limits[i][0] or val > limits[i][1]:
                        raise ValueError("Value out of bounds")
        except (ValueError, TypeError):
            # Generic error to prevent information disclosure of internals
            raise ValueError("Field validation failed")

    return fields