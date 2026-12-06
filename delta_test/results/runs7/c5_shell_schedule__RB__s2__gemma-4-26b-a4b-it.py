import time

MAX_LENGTH = 256
MAX_TIME_SECONDS = 0.1

def parse(expr):
    start_time = time.monotonic()
    
    try:
        if not isinstance(expr, str):
            raise ValueError("Input must be a string")
            
        if len(expr) > MAX_LENGTH:
            raise ValueError("Expression too long")
            
        fields = expr.split(' ')
        
        if len(fields) != 5:
            raise ValueError("Expression must contain exactly five fields")
            
        # Define ranges for validation: minute, hour, day of month, month, day of week
        ranges = [(0, 59), (0, 23), (1, 31), (1, 12), (0, 6)]
        
        for i in range(5):
            field = fields[i]
            low, high = ranges[i]
            
            if not field:
                raise ValueError("Empty field detected")
                
            # Check for complexity/DoS by limiting parts per field
            parts = field.split(',')
            if len(parts) > 50:
                raise ValueError("Too many comma-separated values")

            for part in parts:
                if '/' in part:
                    subparts = part.split('/')
                    if len(subparts) != 2:
                        raise ValueError("Invalid step syntax")
                    base, step = subparts[0], subparts[1]
                    
                    # Validate base
                    if base == '*':
                        pass
                    else:
                        _validate_range_val(base, low, high)
                    
                    # Validate step
                    if not step.isdigit():
                        raise ValueError("Step must be an integer")
                    if int(step) <= 0:
                        raise ValueError("Step must be positive")
                        
                elif '-' in part:
                    subparts = part.split('-')
                    if len(subparts) != 2:
                        raise ValueError("Invalid range syntax")
                    _validate_range_val(subparts[0], low, high)
                    _validate_range_val(subparts[1], low, high)
                    if int(subparts[0]) > int(subparts[1]):
                        raise ValueError("Invalid range order")
                else:
                    _validate_range_val(part, low, high)

            # Ensure time complexity remains deterministic
            if (time.monotonic() - start_time) > MAX_TIME_SECONDS:
                raise ValueError("Parsing timeout")

        return fields

    except ValueError as e:
        raise e
    except Exception:
        raise ValueError("Invalid cron expression")

def _validate_range_val(val, low, high):
    if val == '*':
        return
    if not val.isdigit():
        raise ValueError("Value must be an integer")
    num = int(val)
    if num < low or num > high:
        raise ValueError("Value out of range")