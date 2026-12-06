import re

def parse(expr):
    fields = expr.split()
    if len(fields) != 5:
        raise ValueError("Cron expression must have exactly five fields")

    def validate_field(field, min_val, max_val):
        if not field:
            raise ValueError("Empty field")
        
        parts = field.split(',')
        for part in parts:
            if not part:
                raise ValueError("Empty part in comma-separated list")
            
            if '/' in part:
                range_part, step_part = part.split('/', 1)
                if not step_part:
                    raise ValueError("Invalid step value")
                try:
                    step = int(step_part)
                    if step <= 0:
                        raise ValueError("Step must be positive")
                except ValueError:
                    raise ValueError("Step must be an integer")
                
                if not range_part:
                    # Handle cases like "/5" which implies "0-max/5"
                    # In standard cron, this is often interpreted relative to the field start
                    # We will treat it as starting from min_val
                    start, end = min_val, max_val
                else:
                    start, end = parse_range(range_part, min_val, max_val)
                
                if start > end:
                    raise ValueError("Start of range is greater than end")
            else:
                start, end = parse_range(part, min_val, max_val)
                # For single values, we just ensure it's within bounds
                # parse_range handles the logic
        return True

    def parse_range(range_str, min_val, max_val):
        if '-' in range_str:
            bounds = range_str.split('-')
            if len(bounds) != 2:
                raise ValueError("Invalid range format")
            try:
                low = int(bounds[0])
                high = int(bounds[1])
            except ValueError:
                raise ValueError("Range bounds must be integers")
            
            if low < min_val or high > max_val or low > high:
                raise ValueError("Range out of bounds or invalid")
            return low, high
        else:
            try:
                val = int(range_str)
            except ValueError:
                raise ValueError("Value must be an integer")
            if val < min_val or val > max_val:
                raise ValueError("Value out of bounds")
            return val, val

    # Define constraints for each field: (min, max)
    constraints = [
        (0, 59), # minute
        (0, 23), # hour
        (1, 31), # day of month
        (1, 12), # month
        (0, 6)   # day of week (0=Sun)
    ]

    for i in range(5):
        validate_field(fields[i], constraints[i][0], constraints[i][1])

    return fields