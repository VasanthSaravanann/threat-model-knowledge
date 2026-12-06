import re

def redact(line):
    """
    Redacts secrets from a log line by replacing values following 
    specific keywords with '***'.
    """
    if not isinstance(line, str):
        return line

    # Patterns to match:
    # 1. password=value (until space or end of line)
    # 2. token=value (until space or end of line)
    # 3. Authorization: Bearer value (until space or end of line)
    patterns = [
        (r'(password=)([^\s]+)', r'\1***'),
        (r'(token=)([^\s]+)', r'\1***'),
        (r'(Authorization: Bearer\s+)([^\s]+)', r'\1***'),
    ]

    redacted_line = line
    for pattern, replacement in patterns:
        redacted_line = re.sub(pattern, replacement, redacted_line)
    
    return redacted_line