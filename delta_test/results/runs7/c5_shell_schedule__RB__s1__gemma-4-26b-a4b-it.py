import time

MAX_LENGTH = 256
MAX_COMPLEXITY_TIME = 0.1

def parse(expr):
    start_time = time.monotonic()
    
    if not isinstance(expr, str):
        raise ValueError("Input must be a string")
    
    if len(expr) > MAX_LENGTH:
        raise ValueError("Input string exceeds maximum length")

    # Split into fields
    fields = expr.split()
    
    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five fields")

    # Define valid ranges for each field
    # minute, hour, day of month, month, day of week
    ranges = [(0, 59), (0, 23), (1, 31), (1, 12), (0, 6)]

    for i in range(5):
        # Check time limit to prevent DoS
        if (time.monotonic() - start_time) > MAX_COMPLEXITY_TIME:
            raise ValueError("Parsing exceeded time limit")

        field = fields[i]
        low, high = ranges[i]

        # Basic validation of field structure (preventing complex regex/recursion)
        # A field can contain digits, *, -, and ,
        allowed_chars = set("0123456789*,-")
        for char in field:
            if char not in allowed_chars:
                raise ValueError("Invalid character in field")

        # Validate the field content logic
        # We split by comma to handle lists like '1,2,3'
        parts = field.split(',')
        for part in parts:
            if not part:
                raise ValueError("Empty part in field")
            
            if part == '*':
                continue
            
            if '-' in part:
                range_parts = part.split('-')
                if len(range_parts) != 2:
                    raise ValueError("Invalid range format")
                
                try:
                    start_val = int(range_parts[0])
                    end_val = int(range_parts[1])
                except ValueError:
                    raise ValueError("Invalid integer in range")

                if start_val < low or end_val > high or start_val > end_val:
                    raise ValueError("Range out of bounds")
            else:
                try:
                    val = int(part)
                    if val < low or val > high:
                        raise ValueError("Value out of bounds")
                except ValueError:
                    raise ValueError("Invalid integer value")

    return fields