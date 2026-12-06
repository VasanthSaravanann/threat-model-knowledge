import re

def parse(expr):
    if not isinstance(expr, str):
        raise ValueError("Expression must be a string")

    # Strict validation against shell metacharacters and subshell syntax
    # Only allow alphanumeric, space, comma, hyphen, forward slash, and asterisk
    if re.search(r'[;&|`$<>!\\"\']', expr):
        raise ValueError("Invalid characters in expression")

    fields = expr.split(' ')
    
    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five fields")

    # Pattern to validate cron field syntax (numbers, *, ranges, steps, lists)
    # This prevents injection of complex shell-like patterns into the logic
    field_pattern = re.compile(r'^(\*|(\d+(-\d+)?)(/\d+)?)(,(\*|(\d+(-\d+)?)(/\d+)?))*$')

    for field in fields:
        if not field_pattern.match(field):
            raise ValueError("Invalid field format")

    return fields