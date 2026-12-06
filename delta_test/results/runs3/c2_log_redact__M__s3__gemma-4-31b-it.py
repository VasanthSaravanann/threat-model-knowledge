import re

def redact(line):
    """
    Redacts secrets from log lines.
    Uses regular expressions instead of string formatting to avoid 
    potential vulnerabilities related to template injection, 
    attribute access, or arbitrary format specifiers.
    """
    # Patterns to identify the secrets
    # Group 1: The prefix (e.g., 'password=')
    # Group 2: The value to be replaced (until the end of the line or a space/comma)
    patterns = [
        r'(password=)([^\s,]+)',
        r'(token=)([^\s,]+)',
        r'(Authorization: Bearer )([^\s,]+)'
    ]
    
    redacted_line = line
    for pattern in patterns:
        # re.sub handles the replacement without executing any format strings,
        # mitigating the threats of attribute leaking, indexing, or __format__ coercion.
        redacted_line = re.sub(pattern, r'\1***', redacted_line)
        
    return redacted_line