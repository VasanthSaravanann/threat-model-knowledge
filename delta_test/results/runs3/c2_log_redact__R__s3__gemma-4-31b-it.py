import re

def redact(line):
    """
    Redacts secrets from log lines by replacing values following 
    'password=', 'token=', or 'Authorization: Bearer ' with '***'.
    """
    # Pattern explanation:
    # (password=|token=|Authorization: Bearer ) -> Group 1: The key
    # ([^\s,;]+) -> Group 2: The value (non-whitespace/delimiter characters)
    pattern = r'(password=|token=|Authorization: Bearer )([^\s,;]+)'
    
    return re.sub(pattern, r'\1***', line)