import re

def parse(expr):
    """
    Parses a cron-style schedule string into five fields.
    Validates that the input contains exactly five fields and that each field
    consists only of characters allowed in cron expressions to prevent 
    shell injection or resource exhaustion.
    """
    if not isinstance(expr, str):
        raise ValueError("Expression must be a string")

    # Split by whitespace and filter out empty strings to handle multiple spaces
    fields = expr.split()

    if len(fields) != 5:
        raise ValueError("Invalid number of fields: expected 5")

    # Allowed characters in a cron field:
    # digits (0-9), asterisk (*), comma (,), hyphen (-), slash (/), 
    # and alphanumeric characters for named shortcuts (like JAN, SUN)
    # This whitelist explicitly excludes shell metacharacters: ; ` $ ( ) < > | & \n \r
    pattern = re.compile(r'^[0-9\*\,\-\/a-zA-Z]+$')

    for field in fields:
        if not pattern.match(field):
            raise ValueError("Invalid characters detected in cron field")

    return fields