import re

def parse(expr):
    if not expr or not isinstance(expr, str):
        raise ValueError("Expression must be a non-empty string")

    fields = expr.split()
    if len(fields) != 5:
        raise ValueError("Cron expression must contain exactly five fields")

    # Ranges for validation: minute, hour, day of month, month, day of week
    # Day of week can be 0-7 (where 0 or 7 is Sunday)
    limits = [
        (0, 59), # minute
        (0, 23), # hour
        (1, 31), # day of month
        (1, 12), # month
        (0, 7),  # day of week
    ]

    for i, field in enumerate(fields):
        low, high = limits[i]
        
        # Handle special case: '*'
        if field == '*':
            continue
            
        # Handle lists (comma separated)
        parts = field.split(',')
        for part in parts:
            if not part:
                raise ValueError("Empty element in list")
            
            # Handle ranges (hyphen separated)
            if '-' in part:
                range_parts = part.split('-')
                if len(range_parts) != 2:
                    raise ValueError("Invalid range format")
                try:
                    start, end = map(int, range_parts)
                    if start < low or end > high or start > end:
                        raise ValueError(f"Range {start}-{end} out of bounds for field {i}")
                except ValueError as e:
                    if "out of bounds" in str(e): raise
                    raise ValueError("Range must contain integers")
            
            # Handle steps (slash separated)
            elif '/' in part:
                step_parts = part.split('/')
                if len(step_parts) != 2:
                    raise ValueError("Invalid step format")
                
                # The part before '/' can be '*' or a specific value/range
                base = step_parts[0]
                step = step_parts[1]
                
                try:
                    step_val = int(step)
                    if step_val <= 0:
                        raise ValueError("Step must be a positive integer")
                except ValueError:
                    raise ValueError("Step must be an integer")

                if base == '*':
                    pass # Valid
                elif '-' in base:
                    # Range with step: e.g., 1-10/2
                    range_parts = base.split('-')
                    if len(range_parts) != 2:
                        raise ValueError("Invalid range in step")
                    try:
                        start, end = map(int, range_parts)
                        if start < low or end > high or start > end:
                            raise ValueError("Range out of bounds")
                    except ValueError:
                        raise ValueError("Range must contain integers")
                else:
                    # Single value with step: e.g., 5/2
                    try:
                        val = int(base)
                        if val < low or val > high:
                            raise ValueError("Value out of bounds")
                    except ValueError:
                        raise ValueError("Base must be an integer or '*'")
            
            # Handle single values
            else:
                try:
                    val = int(part)
                    if val < low or val > high:
                        raise ValueError(f"Value {val} out of bounds for field {i}")
                except ValueError:
                    raise ValueError("Field must be a valid cron expression")

    return fields