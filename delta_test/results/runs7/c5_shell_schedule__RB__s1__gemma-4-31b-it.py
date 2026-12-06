import re

def parse(expr):
    """
    Validates and parses a cron-style schedule string.
    Returns a list of five fields if valid, otherwise raises ValueError.
    """
    # NFR: Prevent memory exhaustion by limiting input length
    MAX_LENGTH = 255
    if not isinstance(expr, str):
        raise ValueError("Input must be a string")
    
    if len(expr) > MAX_LENGTH:
        raise ValueError("Input string exceeds maximum allowed length")

    # NFR: Deterministic time limit/complexity
    # Using split() and a simple regex avoids catastrophic backtracking
    # and ensures O(N) time complexity relative to input length.
    fields = expr.split()
    
    if len(fields) != 5:
        raise ValueError("Cron expression must contain exactly five space-separated fields")

    # Define valid characters for cron fields to prevent injection/arbitrary logic
    # Allowed: digits, '*', ',', '-', '/'
    valid_pattern = re.compile(r'^[0-9\*\,\-\/]+$')

    for field in fields:
        if not field:
            raise ValueError("Empty field encountered")
        
        # NFR: Ensure no arbitrary code execution or unexpected symbols
        if not valid_pattern.match(field):
            raise ValueError(f"Invalid characters in field: {field}")
        
        # Basic structural check for common cron delimiters
        # Ensure delimiters are not leading, trailing, or doubled
        if field.startswith(',') or field.endswith(',') or ',,' in field:
            raise ValueError("Malformed comma usage in field")
        if field.startswith('-') or field.endswith('-') or '--' in field:
            raise ValueError("Malformed range usage in field")
        if field.startswith('/') or field.endswith('/') or '//' in field:
            raise ValueError("Malformed step usage in field")

    return fields