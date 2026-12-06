import re

def parse(expr):
    if not isinstance(expr, str):
        raise ValueError("Expression must be a string")

    # Refuse shell metacharacters and subshell syntax
    # Prohibiting characters like ;, &, |, <, >, $, (, ), `, \, ", '
    forbidden = set(';&|<>$(`,\\"\'')
    if any(char in forbidden for char in expr):
        raise ValueError("Expression contains forbidden shell characters")

    # Split by whitespace
    fields = expr.split()

    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five fields")

    # Validate that each field contains only allowed cron characters:
    # digits, *, ,, -, / and whitespace (already split)
    allowed_pattern = re.compile(r'^[0-9\*\,\-\/ ]+$')
    
    for field in fields:
        if not allowed_pattern.match(field):
            raise ValueError(f"Invalid characters in field: {field}")

    return fields