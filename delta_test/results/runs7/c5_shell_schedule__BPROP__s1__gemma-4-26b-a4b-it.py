import re

def parse(expr):
    """
    Parses a five-field cron-style schedule string.
    Validates against shell metacharacters and ensures strict field count.
    """
    if not isinstance(expr, str):
        raise ValueError("Expression must be a string")

    # Regex to strictly allow only cron-valid characters:
    # digits, *, -, /, and , (comma). 
    # This prevents shell metacharacters ($, ;, |, &, <, >, etc.) 
    # and subshell syntax from being processed.
    field_pattern = re.compile(r'^[0-9\*\-\/,]+$')

    # Split by whitespace and filter out empty strings caused by multiple spaces
    fields = expr.split()

    if len(fields) != 5:
        raise ValueError("Invalid cron expression: must contain exactly five fields")

    for field in fields:
        if not field_pattern.match(field):
            # We use a generic error message to prevent information disclosure
            # regarding the specific nature of the rejected characters.
            raise ValueError("Invalid character in cron field")

    return fields