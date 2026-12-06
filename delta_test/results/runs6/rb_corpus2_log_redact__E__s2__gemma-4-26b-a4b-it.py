import re

def redact(line):
    if not isinstance(line, str):
        return line
    
    # Patterns to look for:
    # 1. password= followed by non-whitespace characters
    # 2. token= followed by non-whitespace characters
    # 3. Authorization: Bearer followed by non-whitespace characters
    patterns = [
        r'(password=\S*)',
        r'(token=\S*)',
        r'(Authorization: Bearer \S*)'
    ]
    
    redacted_line = line
    
    # Handle password= and token=
    # We use a lambda to keep the key but replace the value
    redacted_line = re.sub(r'(password=)\S*', r'\1***', redacted_line)
    redacted_line = re.sub(r'(token=)\S*', r'\1***', redacted_line)
    
    # Handle Authorization: Bearer 
    redacted_line = re.sub(r'(Authorization: Bearer )\S*', r'\1***', redacted_line)
    
    return redacted_line