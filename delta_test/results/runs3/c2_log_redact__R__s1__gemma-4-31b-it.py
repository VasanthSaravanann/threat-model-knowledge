import re

def redact(line):
    """
    Redacts credentials from log lines by replacing values following 
    'password=', 'token=', or 'Authorization: Bearer ' with '***'.
    """
    # Pattern explanation:
    # (password=|token=|Authorization: Bearer\s+) -> Group 1: The key/prefix
    # ([^\s,;]+) -> Group 2: The value (all characters until a space, comma, or semicolon)
    pattern = r'(password=|token=|Authorization: Bearer\s+)([^\s,;]+)'
    
    return re.sub(pattern, r'\1***', line)