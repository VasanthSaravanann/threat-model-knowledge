import re

def parse(expr):
    if not expr:
        raise ValueError("Empty expression")

    fields = expr.split(' ')
    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five space-separated fields")

    # Valid ranges for cron fields: minute, hour, day of month, month, day of week
    ranges = [
        (0, 59), # minute
        (0, 23), # hour
        (1, 31), # day of month
        (1, 12), # month
        (0, 6)   # day of week
    ]

    # Allowed characters: digits, *, -, /, ,
    allowed_chars = re.compile(r'^[0-9\*\-,/]+$')

    for i, field in enumerate(fields):
        if not field:
            raise ValueError("Field cannot be empty")
        
        if not allowed_chars.match(field):
            raise ValueError(f"Invalid characters in field {i+1}")

        # We need to validate that any numeric value present is within the specific range.
        # This handles lists (1,2,3), ranges (1-5), and steps (*/2).
        # Split by common delimiters to find all numeric parts.
        parts = re.split(r'[\*,/-]', field)
        
        # Filter out empty strings from the split (e.g., from leading/trailing delimiters)
        # and check if the remaining parts are valid integers within the range.
        for part in parts:
            if part:
                try:
                    val = int(part)
                    low, high = ranges[i]
                    if not (low <= val <= high):
                        raise ValueError(f"Value {val} out of range for field {i+1}")
                except ValueError as e:
                    if "out of range" in str(e):
                        raise e
                    raise ValueError(f"Non-integer characters found in field {i+1}")

    return fields