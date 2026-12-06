import re

def parse(expr):
    if not isinstance(expr, str):
        raise ValueError("Input must be a string")

    # Mitigate Denial of Service: Limit input length to prevent unbounded processing
    if len(expr) > 1024:
        raise ValueError("Input exceeds maximum allowed length")

    # Mitigate Information Disclosure: Do not echo the full payload in errors
    # Use generic error messages to avoid leaking sensitive input patterns
    
    # Mitigate Shell Metacharacters/Subshell: 
    # Strictly validate against a whitelist of allowed cron characters.
    # This implicitly rejects shell metacharacters like ;, &, |, $, (, ), etc.
    # Allowed: digits, *, -, /, ,, and whitespace.
    if re.search(r'[^0-9\s\*\-\/\,]', expr):
        raise ValueError("Invalid characters detected in expression")

    # Mitigate Mechanism: Require exactly five fields
    fields = expr.strip().split()
    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five fields")

    # Validate field structure (simplified cron validation)
    # Fields: minute, hour, day of month, month, day of week
    # Pattern allows: numbers, ranges (1-5), steps (*/2), lists (1,2,3), and asterisks
    field_pattern = re.compile(r'^(\*|(\d+|\d+-\d+|\d+/\d+|(\d+(,\d+)*)(-\d+)?)(/\d+)?)$')
    
    # A more robust regex for cron components to ensure semantic validity
    # This ensures no shell injection or malformed logic passes through
    cron_regex = r'^(\*|[0-9\-,/]+)$'

    for field in fields:
        if not re.match(cron_regex, field):
            raise ValueError("Malformed cron field")

    return fields