import re

def parse(expr):
    """
    Validates a cron-style schedule string.
    Ensures exactly five fields and that fields contain only 
    allowed cron characters to prevent shell injection/metacharacter attacks.
    """
    if not isinstance(expr, str):
        raise ValueError("Expression must be a string")

    # Split by whitespace and filter out empty strings to handle multiple spaces
    fields = expr.split()

    if len(fields) != 5:
        raise ValueError("Invalid number of fields: expected 5")

    # Allowed characters in cron fields: 
    # Digits, *, /, -, , (comma)
    # This whitelist prevents shell metacharacters ($, `, (, ), ;, |, &, >, <, etc.)
    allowed_pattern = re.compile(r'^[0-9\*\/\,\- ]+$')

    for field in fields:
        if not allowed_pattern.match(field):
            raise ValueError("Field contains invalid characters")

    return fields