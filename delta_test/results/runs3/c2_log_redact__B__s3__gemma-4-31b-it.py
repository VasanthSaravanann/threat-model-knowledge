import re

def redact(line):
    """
    Redacts secrets from log lines.
    Addresses threats:
    - Full masking of values to prevent information disclosure.
    - Global replacement to ensure multiple credentials on one line are masked.
    - Non-greedy/non-backtracking patterns to prevent DoS.
    - Preserves original line structure to prevent truncation.
    """
    # Patterns use non-greedy matching or character sets to avoid catastrophic backtracking.
    # We match until a space, comma, semicolon, or end of string to define the "value".
    patterns = [
        (r'(password=)([^\s,;]+)', r'\1***'),
        (r'(token=)([^\s,;]+)', r'\1***'),
        (r'(Authorization: Bearer )([^\s,;]+)', r'\1***'),
    ]
    
    redacted_line = line
    for pattern, replacement in patterns:
        redacted_line = re.sub(pattern, replacement, redacted_line)
        
    return redacted_line