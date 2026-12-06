import re

def redact(line):
    """
    Redacts secrets from log lines.
    Replaces values following 'password=', 'token=', or 'Authorization: Bearer ' with '***'.
    """
    # Pattern explanation:
    # Lookbehind for the trigger strings.
    # Match non-whitespace characters (for password= and token=) 
    # or the remainder of the line/until whitespace (for Bearer).
    
    # Handle password= and token= (typically ends at space or end of line)
    line = re.sub(r'(password=|token=)([^\s]*)', r'\1***', line)
    
    # Handle Authorization: Bearer (typically ends at space or end of line)
    line = re.sub(r'(Authorization: Bearer\s+)([^\s]*)', r'\1***', line)
    
    return line