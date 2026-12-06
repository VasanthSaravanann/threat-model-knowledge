import re

def parse(expr):
    if not isinstance(expr, str):
        raise ValueError("Expression must be a string")
    
    fields = expr.split()
    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five fields")

    # Standard cron fields: minute, hour, day of month, month, day of week
    # Ranges: 0-59, 0-23, 1-31, 1-12, 0-6 (or 1-7)
    limits = [
        (0, 59), # minute
        (0, 23), # hour
        (1, 31), # day of month
        (1, 12), # month
        (0, 6)   # day of week
    ]

    def validate_field(field, min_val, max_val):
        if field == '*':
            return True
        
        # Handle lists (e.g., 1,2,3)
        parts = field.split(',')
        for part in parts:
            if not part:
                raise ValueError("Empty part in list")
            
            # Handle ranges (e.g., 1-5)
            if '-' in part:
                range_parts = part.split('-')
                if len(range_parts) != 2:
                    raise ValueError("Invalid range format")
                try:
                    start = int(range_parts[0])
                    end = int(range_parts[1])
                except ValueError:
                    raise ValueError("Range components must be integers")
                
                if start > end or start < min_val or end > max_val:
                    raise ValueError("Range out of bounds")
                
                # Check if range is continuous (simple check for integers)
                # Standard cron allows 1-5, but we just ensure integers are valid
            else:
                # Handle single values or steps (e.g., */2 or 1/2)
                if '/' in part:
                    step_parts = part.split('/')
                    if len(step_parts) != 2:
                        raise ValueError("Invalid step format")
                    try:
                        base = step_parts[0]
                        step = int(step_parts[1])
                        if step <= 0:
                            raise ValueError("Step must be positive")
                        
                        if base == '*':
                            # Valid: */2
                            pass
                        elif base.isdigit():
                            val = int(base)
                            if val < min_val or val > max_val:
                                raise ValueError("Base out of bounds")
                        else:
                            raise ValueError("Invalid base in step")
                    except ValueError as e:
                        if "Step must be positive" in str(e): raise e
                        raise ValueError("Invalid step format")
                else:
                    try:
                        val = int(part)
                        if val < min_val or val > max_val:
                            raise ValueError("Value out of bounds")
                    except ValueError:
                        raise ValueError("Field must be integer, *, or valid expression")
        return True

    for i in range(5):
        validate_field(fields[i], limits[i][0], limits[i][1])

    return fields