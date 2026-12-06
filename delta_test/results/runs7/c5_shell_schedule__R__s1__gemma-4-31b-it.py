import re

def parse(expr):
    """
    Validates a cron-style schedule string and returns the list of five fields.
    Refuses shell metacharacters and subshell syntax.
    """
    if not isinstance(expr, str):
        raise ValueError("Expression must be a string")

    # Define forbidden shell metacharacters and subshell syntax
    # This includes: ; & | < > ( ) ` $ " ' \ !
    forbidden_chars = set(';&|<>()$`"\'\\!')
    if any(char in forbidden_chars for char in expr):
        raise ValueError("Expression contains forbidden shell metacharacters")

    # Split by whitespace
    fields = expr.split()

    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five fields")

    # Validate each field for allowed cron characters: digits, *, ,, -, /
    # If a field contains any character outside this set, it's invalid.
    allowed_pattern = re.compile(r'^[0-9\*\,\-\/]+$')
    
    for field in fields:
        if not allowed_pattern.match(field):
            raise ValueError(f"Invalid characters in field: {field}")

    return fields