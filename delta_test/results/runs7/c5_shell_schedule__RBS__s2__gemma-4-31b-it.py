def parse(expr):
    if not expr or not isinstance(expr, str):
        raise ValueError("Invalid input type")

    fields = expr.split(' ')
    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five space-separated fields")

    # Check for empty fields resulting from consecutive spaces
    if any(not field for field in fields):
        raise ValueError("Expression contains empty field components")

    # Valid characters: digits, *, -, ,, /
    valid_chars = set("0123456789*-,/ ")
    if not set(expr).issubset(valid_chars):
        raise ValueError("Expression contains invalid characters")

    # Define ranges for cron fields: (min, max)
    # Minute, Hour, Day of Month, Month, Day of Week
    ranges = [
        (0, 59),
        (0, 23),
        (1, 31),
        (1, 12),
        (0, 6)
    ]

    def validate_component(component, min_val, max_val):
        # Handle asterisk
        if component == '*':
            return

        # Split by comma for lists
        parts = component.split(',')
        for part in parts:
            if not part:
                raise ValueError("Empty component in list")
            
            # Handle slashes for increments
            if '/' in part:
                subparts = part.split('/')
                if len(subparts) != 2:
                    raise ValueError("Invalid slash usage")
                
                # Validate the range part (before /)
                validate_range(subparts[0], min_val, max_val)
                
                # Validate the increment part (after /)
                inc = subparts[1]
                if not inc.isdigit():
                    raise ValueError("Increment must be an integer")
                if int(inc) <= 0:
                    raise ValueError("Increment must be greater than zero")
            else:
                validate_range(part, min_val, max_val)

    def validate_range(r, min_val, max_val):
        if r == '*':
            return
        
        if '-' in r:
            bounds = r.split('-')
            if len(bounds) != 2:
                raise ValueError("Invalid hyphen usage")
            
            start, end = bounds
            if not (start.isdigit() and end.isdigit()):
                raise ValueError("Range bounds must be integers")
            
            s_val, e_val = int(start), int(end)
            if s_val < min_val or e_val > max_val or s_val > e_val:
                raise ValueError(f"Value out of range ({min_val}-{max_val})")
        else:
            if not r.isdigit():
                raise ValueError("Field must be an integer")
            val = int(r)
            if val < min_val or val > max_val:
                raise ValueError(f"Value out of range ({min_val}-{max_val})")

    for i in range(5):
        validate_component(fields[i], ranges[i][0], ranges[i][1])

    return fields