import re

def parse(expr):
    if not expr:
        raise ValueError("Expression cannot be empty")

    fields = expr.split(' ')
    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five space-separated fields")

    # Check for empty fields (consecutive spaces)
    for field in fields:
        if not field:
            raise ValueError("Expression contains empty field components")

    # Allowed characters: digits, *, -, ,, /
    allowed_chars = set("0123456789*-,/")
    
    # Range definitions for cron fields: (min, max)
    # 0: minute, 1: hour, 2: day of month, 3: month, 4: day of week
    ranges = [
        (0, 59),
        (0, 23),
        (1, 31),
        (1, 12),
        (0, 6)
    ]

    for i, field in enumerate(fields):
        # Validate characters
        if not all(char in allowed_chars for char in field):
            raise ValueError(f"Invalid characters in field {i}")

        # Validate numeric values within the field
        # We extract all contiguous sequences of digits to check their range
        numbers = re.findall(r'\d+', field)
        for num_str in numbers:
            val = int(num_str)
            low, high = ranges[i]
            if val < low or val > high:
                raise ValueError(f"Value {val} out of range for field {i}")

    return fields