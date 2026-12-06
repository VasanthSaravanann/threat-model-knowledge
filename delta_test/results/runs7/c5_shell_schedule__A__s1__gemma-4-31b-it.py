import re

def parse(expr):
    if not expr:
        raise ValueError("Expression cannot be empty")
    
    fields = expr.split()
    if len(fields) != 5:
        raise ValueError("Expression must have exactly five fields")

    # Range definitions for cron fields: minute, hour, day of month, month, day of week
    ranges = [
        (0, 59), # minute
        (0, 23), # hour
        (1, 31), # day of month
        (1, 12), # month
        (0, 6)   # day of week (0-6, where 0 is Sunday)
    ]

    for i, field in enumerate(fields):
        low, high = ranges[i]
        
        # Handle '*' wildcard
        if field == '*':
            continue
            
        # Handle comma-separated lists
        parts = field.split(',')
        for part in parts:
            if not part:
                raise ValueError("Empty field part")
                
            # Handle steps (e.g., */2, 1-10/2)
            if '/' in part:
                subparts = part.split('/')
                if len(subparts) != 2:
                    raise ValueError("Invalid step format")
                
                range_part, step_part = subparts
                
                # Validate step
                if not step_part.isdigit() or int(step_part) <= 0:
                    raise ValueError("Step must be a positive integer")
                
                # Validate range part of the step
                if range_part == '*':
                    pass
                else:
                    # Recurse check on range_part (without the /)
                    validate_range(range_part, low, high)
            else:
                # Handle ranges (e.g., 1-5) or single numbers
                validate_range(part, low, high)

    return fields

def validate_range(part, low, high):
    if '-' in part:
        bounds = part.split('-')
        if len(bounds) != 2:
            raise ValueError("Invalid range format")
        
        try:
            start, end = int(bounds[0]), int(bounds[1])
        except ValueError:
            raise ValueError("Range bounds must be integers")
            
        if start < low or end > high or start > end:
            raise ValueError(f"Range {part} out of bounds ({low}-{high})")
    else:
        try:
            val = int(part)
        except ValueError:
            raise ValueError("Field must be an integer or range")
            
        if val < low or val > high:
            raise ValueError(f"Value {val} out of bounds ({low}-{high})")