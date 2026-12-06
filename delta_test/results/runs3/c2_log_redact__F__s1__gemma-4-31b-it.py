import re

def redact(line):
    """
    Redacts secrets from log lines based on specific patterns.
    Handles password=, token=, and Authorization: Bearer patterns.
    """
    # Pattern 1: Matches 'password=' or 'token=' followed by non-whitespace characters
    # Pattern 2: Matches 'Authorization: Bearer ' followed by non-whitespace characters
    patterns = [
        r'(password=|token=)([^\s]+)',
        r'(Authorization: Bearer )([^\s]+)'
    ]
    
    redacted_line = line
    for pattern in patterns:
        # Use a lambda to keep the key/prefix and replace only the value
        redacted_line = re.sub(pattern, lambda m: m.group(1) + '***', redacted_line)
        
    return redacted_line