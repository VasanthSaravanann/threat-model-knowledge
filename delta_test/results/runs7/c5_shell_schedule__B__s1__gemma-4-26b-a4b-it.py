import re

def parse(expr):
    """
    Parses a five-field cron expression.
    Addresses threats:
    - Refuses shell metacharacters and subshell syntax via strict regex validation.
    - Requires exactly five fields.
    - Limits input length to prevent DoS.
    - Prevents Information Disclosure by returning generic error messages.
    """
    # Mitigation: Denial of Service (Limit input length)
    if not isinstance(expr, str) or len(expr) > 256:
        raise ValueError("Invalid input")

    # Mitigation: Information Disclosure (Generic error)
    # Mitigation: Shell metacharacters/Subshell (Strict character whitelist)
    # Valid cron characters: digits, *, -, /, and ,
    # We use a regex to ensure only these characters exist in the entire string
    if re.search(r'[^0-9\*\/\,\-\s]', expr):
        raise ValueError("Invalid input")

    fields = expr.split()

    # Mitigation: Exactly five fields
    if len(fields) != 5:
        raise ValueError("Invalid input")

    # Validate field structure (Basic cron syntax validation)
    # Field pattern: sequences of (digits, *, -, /, or ,)
    field_pattern = re.compile(r'^[\d\*\/\,\-]+$')
    
    for field in fields:
        if not field_pattern.match(field):
            raise ValueError("Invalid input")

    return fields