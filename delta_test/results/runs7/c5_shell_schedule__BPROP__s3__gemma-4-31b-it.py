import re

def parse(expr):
    """
    Parses a cron-style schedule string.
    Validates that the expression consists of exactly five fields.
    Ensures no shell metacharacters or subshell syntax are present
    to prevent injection attacks.
    """
    if not isinstance(expr, str):
        raise ValueError("Expression must be a string")

    # Strictly allow only characters used in cron expressions:
    # Digits, asterisks, commas, hyphens, slashes, and whitespace.
    # This explicitly rejects shell metacharacters like ;, &, |, $, `, (, ), <, >, etc.
    if re.search(r'[^0-9,*\/ \-]', expr):
        raise ValueError("Invalid characters detected in expression")

    # Split by whitespace and remove empty strings caused by multiple spaces
    fields = expr.split()

    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five fields")

    return fields