import re

def parse(expr):
    if not expr:
        raise ValueError("Empty expression")

    fields = expr.split(' ')
    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five space-separated fields")

    # Allowed characters: digits, *, -, ,, /
    if not re.match(r'^[0-9\*\,\-\/]+$', expr.replace(' ', '')):
        raise ValueError("Expression contains invalid characters")

    # Define ranges for: minute, hour, day of month, month, day of week
    ranges = [(0, 59), (0, 23), (1, 31), (1, 12), (0, 6)]

    parsed_fields = []

    for i, field in enumerate(fields):
        if not field:
            raise ValueError("Empty field component detected")
        
        limit_min, limit_max = ranges[i]
        
        # Check for consecutive delimiters (e.g., ,, or // or --)
        if any(pair in field for pair in [',,', '//', '--', ',/', '/,']):
            raise ValueError("Redundant or consecutive delimiters detected")

        # Split by comma for lists
        parts = field.split(',')
        field_values = []

        for part in parts:
            if not part:
                raise ValueError("Empty component in comma-separated list")
            
            # Handle step/slash syntax: base/step
            if '/' in part:
                subparts = part.split('/')
                if len(subparts) != 2:
                    raise ValueError("Invalid slash syntax")
                
                base_str, step_str = subparts[0], subparts[1]
                
                # Base can be * or a range or a number
                if base_str == '*':
                    base_range = (limit_min, limit_max)
                elif '-' in base_str:
                    b_parts = base_str.split('-')
                    if len(b_parts) != 2:
                        raise ValueError("Invalid hyphen syntax")
                    try:
                        low, high = int(b_parts[0]), int(b_parts[1])
                        if not (limit_min <= low <= limit_max and limit_min <= high <= limit_max):
                            raise ValueError("Value out of range")
                        if low > high:
                            raise ValueError("Lower bound greater than upper bound")
                        base_range = (low, high)
                    except ValueError as e:
                        if "out of range" in str(e): raise e
                        raise ValueError("Non-integer character in range")
                else:
                    try:
                        val = int(base_str)
                        if not (limit_min <= val <= limit_max):
                            raise ValueError("Value out of range")
                        base_range = (val, val)
                    except ValueError as e:
                        if "out of range" in str(e): raise e
                        raise ValueError("Non-integer character")

                # Step must be integer > 0
                try:
                    step = int(step_str)
                    if step <= 0:
                        raise ValueError("Step must be positive")
                except ValueError:
                    raise ValueError("Non-integer character in step")
                
                field_values.append(('step', base_range, step))
            
            elif '-' in part:
                # Handle range: start-end
                b_parts = part.split('-')
                if len(b_parts) != 2:
                    raise ValueError("Invalid hyphen syntax")
                try:
                    low, high = int(b_parts[0]), int(b_parts[1])
                    if not (limit_min <= low <= limit_max and limit_min <= high <= limit_max):
                        raise ValueError("Value out of range")
                    if low > high:
                        raise ValueError("Lower bound greater than upper bound")
                    field_values.append(('range', (low, high)))
                except ValueError as e:
                    if "out of range" in str(e): raise e
                    raise ValueError("Non-integer character in range")
            
            else:
                # Handle single number or asterisk
                if part == '*':
                    field_values.append(('range', (limit_min, limit_max)))
                else:
                    try:
                        val = int(part)
                        if not (limit_min <= val <= limit_max):
                            raise ValueError("Value out of range")
                        field_values.append(('range', (val, val)))
                    except ValueError as e:
                        if "out of range" in str(e): raise e
                        raise ValueError("Non-integer character")

        parsed_fields.append(field_values)

    return parsed_fields