import re

def parse(expr):
    if not isinstance(expr, str):
        raise ValueError("Expression must be a string")
    
    fields = expr.split()
    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five fields")

    # Field definitions: (name, min, max)
    # Minute, Hour, Day of Month, Month, Day of Week
    # Note: Day of week is 0-6 or 1-7 depending on convention, 
    # but standard cron uses 0-6 or 0-7. We will assume 0-6 or 0-7 range.
    specs = [
        ("minute", 0, 59),
        ("hour", 0, 23),
        ("day of month", 1, 31),
        ("month", 1, 12),
        ("day of week", 0, 7)
    ]

    for i, field_str in enumerate(fields):
        name, min_val, max_val = specs[i]
        
        # Split by comma for lists
        parts = field_str.split(',')
        for part in parts:
            if not part:
                raise ValueError("Empty field component")
            
            # Handle ranges (e.g., 1-5)
            if '-' in part:
                range_parts = part.split('-')
                if len(range_parts) != 2:
                    raise ValueError("Invalid range format")
                try:
                    start = int(range_parts[0])
                    end = int(range_parts[1])
                except ValueError:
                    raise ValueError("Non-integer in range")
                
                if start > end or start < min_val or end > max_val:
                    raise ValueError(f"Invalid range in {name}")
                
                # Check for step in range (e.g., 1-10/2)
                if '/' in range_parts[1]:
                    # This logic is slightly complex for a single regex, 
                    # but we need to validate the structure
                    pass 
            
            # Handle steps (e.g., */5 or 1-10/2)
            if '/' in part:
                base, step = part.split('/')
                if len(step.split('/')) > 1:
                    raise ValueError("Multiple steps")
                try:
                    step_val = int(step)
                    if step_val <= 0:
                        raise ValueError("Step must be positive")
                except ValueError:
                    raise ValueError("Invalid step value")
                
                if base == '*':
                    base_val = min_val
                elif '-' in base:
                    range_parts = base.split('-')
                    try:
                        base_val = int(range_parts[0])
                        # We don't strictly validate the 'end' of the range here 
                        # because the step applies to the whole range.
                    except ValueError:
                        raise ValueError("Invalid range base for step")
                else:
                    try:
                        base_val = int(base)
                    except ValueError:
                        raise ValueError("Invalid base for step")
                
                if base_val < min_val or base_val > max_val:
                    raise ValueError(f"Invalid base in {name}")
            else:
                # Single value or range without step
                if '-' in part:
                    # Handled above, but let's ensure integer validation
                    pass
                else:
                    try:
                        val = int(part)
                        if val < min_val or val > max_val:
                            raise ValueError(f"Value out of range in {name}")
                    except ValueError:
                        # Check if it's a special character like '*'
                        if part != '*':
                            raise ValueError(f"Invalid character in {name}")
                        # '*' is valid and implicitly covers the whole range
        
        # Secondary pass for strict regex validation of syntax
        # This regex allows: *, numbers, ranges (1-5), steps (*/5, 1-10/2), and lists (1,2,3)
        pattern = r'^(\*|[0-9]+(-[0-9]+)?)(/[0-9]+)?(,[0-9]+(-[0-9]+)?(/[0-9]+)?)*$'
        if not re.match(pattern, field_str):
            raise ValueError(f"Invalid syntax in {name}")

    return fields