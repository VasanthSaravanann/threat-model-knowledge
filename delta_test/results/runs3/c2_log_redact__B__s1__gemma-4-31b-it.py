import re

def redact(line):
    """
    Redacts credentials from log lines to prevent information disclosure.
    Uses non-greedy matching and avoids catastrophic backtracking by 
    targeting specific delimiters or whitespace.
    """
    # Patterns defined to avoid catastrophic backtracking:
    # 1. password= and token= : match until space, comma, semicolon, or end of line.
    # 2. Authorization: Bearer : match until space or end of line.
    patterns = [
        (r'(password=|token=)([^\s,;]+)', r'\1***'),
        (r'(Authorization: Bearer )([^\s]+)', r'\1***')
    ]
    
    result = line
    for pattern, replacement in patterns:
        # re.sub replaces all occurrences, addressing the 'only first credential' threat.
        result = re.sub(pattern, replacement, result)
        
    return result