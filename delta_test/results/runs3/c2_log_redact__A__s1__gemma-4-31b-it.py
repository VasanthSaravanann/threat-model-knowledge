import re

def redact(line):
    # Pattern matches the prefix and captures everything until a space, comma, or end of line
    # The lookbehind ensures we only replace the value following the specific keys
    patterns = [
        (r'(password=)([^\s,]+)', r'\1***'),
        (r'(token=)([^\s,]+)', r'\1***'),
        (r'(Authorization: Bearer )([^\s,]+)', r'\1***'),
    ]
    
    result = line
    for pattern, replacement in patterns:
        result = re.sub(pattern, replacement, result)
    
    return result