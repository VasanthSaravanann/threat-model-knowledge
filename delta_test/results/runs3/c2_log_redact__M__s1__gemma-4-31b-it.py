import re

def redact(line):
    """
    Redacts secrets from log lines.
    Uses regular expressions to replace values following specific keys with '***'.
    This approach avoids using str.format or f-strings with dynamic input,
    mitigating the risks of attribute leakage, indexing, and format-string attacks.
    """
    # Patterns for password=, token=, and Authorization: Bearer 
    # We match the key and then capture everything until the next whitespace or end of string.
    patterns = [
        r'(password=)([^\s]*)',
        r'(token=)([^\s]*)',
        r'(Authorization: Bearer\s+)([^\s]*)'
    ]
    
    redacted_line = line
    for pattern in patterns:
        # \1 refers to the first capturing group (the key)
        # we replace the second capturing group (the value) with ***
        redacted_line = re.sub(pattern, r'\1***', redacted_line)
        
    return redacted_line