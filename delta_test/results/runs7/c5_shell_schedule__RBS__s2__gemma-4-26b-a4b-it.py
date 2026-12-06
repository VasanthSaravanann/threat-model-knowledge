import re

def parse(expr):
    fields = expr.split()
    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five fields")

    # Allowed characters: digits, *, -, ,, /
    # Note: spaces are handled by split()
    pattern = re.compile(r'^[0-9\*\-\,\/]+$')
    
    ranges = [
        (0, 59), # minute
        (0, 23), # hour
        (1, 31), # day of month
        (1, 12), # month
        (0, 6)   # day of week (0=Sunday)
    ]

    def validate_field(field, min_val, max_val):
        if not pattern.match(field):
            raise ValueError("Invalid characters in field")
        
        # Check for empty components caused by redundant delimiters like ,, or // or ,,
        # A valid field must not have empty strings when splitting by delimiters
        # We check this by ensuring no two delimiters are adjacent and no delimiter is at start/end
        # except for the asterisk which is a single char.
        if field == '*':
            return

        # Check for redundant delimiters: ,, or ,, or ,/ or /,/ etc.
        # Actually, the requirement says "consecutive or redundant delimiters that result in an empty field component"
        # This happens if we have ",," or "//" or ", " etc.
        if any(x in field for x in [',,', '//', ',/', '/,']):
            raise ValueError("Redundant delimiters")
        
        # Check for leading/trailing delimiters in a non-asterisk field
        if field[0] in (',', '/') or field[-1] in (',', '/'):
            raise ValueError("Leading or trailing delimiter")

        # Split by comma to handle lists
        parts = field.split(',')
        for part in parts:
            if not part:
                raise ValueError("Empty field component")
            
            # Handle steps / slash
            if '/' in part:
                sub_parts = part.split('/')
                if len(sub_parts) != 2:
                    raise ValueError("Invalid step format")
                base, step = sub_parts[0], sub_parts[1]
                if not base or not step:
                    raise ValueError("Empty component in step")
                
                # Validate step is integer
                if not step.isdigit():
                    raise ValueError("Step must be an integer")
                
                # Validate base (can be range or *)
                validate_range_part(base, min_val, max_val)
                
                # Validate step value (not strictly required by all cron, but per prompt: "non-integer characters")
                # We check if step is valid integer.
                step_val = int(step)
                if step_val <= 0:
                    raise ValueError("Step must be positive")
            else:
                validate_range_part(part, min_val, max_val)

    def validate_range_part(part, min_val, max_val):
        if part == '*':
            return
        
        if '-' in part:
            sub_parts = part.split('-')
            if len(sub_parts) != 2:
                raise ValueError("Invalid range format")
            start_str, end_str = sub_parts[0], sub_parts[1]
            if not start_str or not end_str:
                raise ValueError("Empty range component")
            
            if not start_str.isdigit() or not end_str.isdigit():
                raise ValueError("Range must be integers")
            
            start, end = int(start_str), int(end_str)
            if not (min_val <= start <= max_val) or not (min_val <= end <= max_val):
                raise ValueError("Range value out of bounds")
            if start > end:
                raise ValueError("Start of range greater than end")
        else:
            if not part.isdigit():
                raise ValueError("Field must be integer or *")
            val = int(part)
            if not (min_val <= val <= max_val):
                raise ValueError("Value out of bounds")

    for i in range(5):
        validate_field(fields[i], ranges[i][0], ranges[i][1])

    return fields