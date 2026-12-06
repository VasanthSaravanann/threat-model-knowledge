import re

def parse(expr):
    if not isinstance(expr, str):
        raise ValueError("Expression must be a string")
    
    fields = expr.split()
    if len(fields) != 5:
        raise ValueError("Cron expression must have exactly five fields")

    # Range definitions for cron fields: minute, hour, day of month, month, day of week
    ranges = [
        (0, 59), # minute
        (0, 23), # hour
        (1, 31), # day of month
        (1, 12), # month
        (0, 6)   # day of week (0-6, Sunday-Saturday)
    ]

    for i, field in enumerate(fields):
        min_val, max_val = ranges[i]
        
        # Handle comma-separated lists
        parts = field.split(',')
        for part in parts:
            if not part:
                raise ValueError("Empty part in comma-separated list")
            
            # Handle ranges (e.g., 1-5)
            if '-' in part:
                sub_parts = part.split('-')
                if len(sub_parts) != 2:
                    raise ValueError("Invalid range format")
                try:
                    start, end = map(int, sub_parts)
                except ValueError:
                    raise ValueError("Range bounds must be integers")
                
                if start < min_val or end > max_val or start > end:
                    raise ValueError(f"Range {part} out of bounds for field {i}")
            
            # Handle step values (e.g., */2, 1-10/2)
            elif '/' in part:
                sub_parts = part.split('/')
                if len(sub_parts) != 2:
                    raise ValueError("Invalid step format")
                
                step_str = sub_parts[1]
                try:
                    step = int(step_str)
                except ValueError:
                    raise ValueError("Step value must be an integer")
                
                if step <= 0:
                    raise ValueError("Step value must be positive")
                
                base = sub_parts[0]
                if base == '*':
                    pass # Valid
                elif '-' in base:
                    # Range with step (e.g., 1-10/2)
                    range_parts = base.split('-')
                    if len(range_parts) != 2:
                        raise ValueError("Invalid range in step expression")
                    try:
                        s, e = map(int, range_parts)
                    except ValueError:
                        raise ValueError("Range bounds in step must be integers")
                    if s < min_val or e > max_val or s > e:
                        raise ValueError(f"Range {base} out of bounds for field {i}")
                else:
                    # Single value with step (e.g., 1/2)
                    try:
                        val = int(base)
                    except ValueError:
                        raise ValueError("Base value in step must be an integer")
                    if val < min_val or val > max_val:
                        raise ValueError(f"Value {base} out of bounds for field {i}")
            
            # Handle wildcards
            elif part == '*':
                pass
            
            # Handle single integers
            else:
                try:
                    val = int(part)
                except ValueError:
                    raise ValueError(f"Invalid character in field: {part}")
                if val < min_val or val > max_val:
                    raise ValueError(f"Value {val} out of bounds for field {i}")

    return fields