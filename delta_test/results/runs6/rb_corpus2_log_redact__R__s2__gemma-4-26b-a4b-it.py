import re

def redact(line):
    """
    Redacts sensitive information from a log line.
    Replaces values following 'password=', 'token=', or 'Authorization: Bearer ' with '***'.
    """
    if not isinstance(line, str):
        raise TypeError("Input must be a string")

    # Pattern 1: password=... (until space, comma, or end of line)
    # Pattern 2: token=... (until space, comma, or end of line)
    # Pattern 3: Authorization: Bearer ... (until space, comma, or end of line)
    
    # Using lookbehind and capturing groups to identify the target values.
    # We use a regex that finds the key and captures the following non-whitespace/non-comma sequence.
    
    patterns = [
        r'(password=)[^,\s]+',
        r'(token=)[^,\s]+',
        r'(Authorization: Bearer )[^\s,]+'
    ]
    
    redacted_line = line
    for pattern in patterns:
        # We use a lambda to keep the prefix and replace the value with ***
        # The pattern groups the prefix in group 1.
        redacted_line = re.sub(pattern, r'\1***', redacted_line)
        
    return redacted_line