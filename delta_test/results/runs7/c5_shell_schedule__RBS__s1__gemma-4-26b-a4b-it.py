import re

def parse(expr):
    fields = expr.split()
    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five fields")

    ranges = [
        (0, 59),  # minute
        (0, 23),  # hour
        (1, 31),  # day of month
        (1, 12),  # month
        (0, 6)    # day of week (0 or 7 often used, but standard is 0-6)
    ]

    # Special case for day of week: allow 0-7 if needed, but requirement implies strict ranges
    # We will stick to standard 0-6 for day of week or adjust if 7 is common.
    # Let's define the specific ranges based on standard cron:
    # min: 0-59, hour: 0-23, dom: 1-31, month: 1-12, dow: 0-6 (or 0-7)
    # Given the prompt asks for "valid cron range", we'll use:
    limit_ranges = [
        (0, 59), (0, 23), (1, 31), (1, 12), (0, 6)
    ]

    for i, field in enumerate(fields):
        if not re.match(r'^[0-9\*\,\/\-]+$', field):
            raise ValueError("Invalid characters in field")

        # Check for empty components caused by redundant delimiters (e.g., ,, or // or ,,)
        if any(x in field for x in [',,', '//', ',/', '/,']):
             raise ValueError("Redundant delimiters")
        
        # Check for trailing/leading delimiters which create empty components
        if field.startswith((',', '/', '-')) or field.endswith((',', '/', '-')):
            raise ValueError("Empty field component due to delimiter position")

        parts = re.split(r'[\,\/]', field)
        for part in parts:
            # Handle ranges within parts
            sub_parts = part.split('-')
            if len(sub_parts) > 2:
                raise ValueError("Invalid range format")
            
            for sub in sub_parts:
                if sub == '*':
                    continue
                if not sub.isdigit():
                    raise ValueError("Non-integer character found")
                
                val = int(sub)
                low, high = limit_ranges[i]
                if not (low <= val <= high):
                    raise ValueError("Value out of range")

        # Validate the logic of the specific field structure
        # This is a simplified check to ensure the field isn't just a series of delimiters
        if all(c in ',/-' for c in field):
             raise ValueError("Field contains no values")

    return fields