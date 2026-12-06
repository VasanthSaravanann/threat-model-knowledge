import re

def redact(line):
    """
    Redacts sensitive credentials from log lines.
    Replaces values following 'password=', 'token=', or 'Authorization: Bearer ' with '***'.
    """
    # Pattern 1: Key-value pairs (password=... or token=...)
    # Matches the key and captures until a space, comma, or end of line
    pattern_kv = r'(password|token)=([^,\s]+)'
    line = re.sub(pattern_kv, r'\1=***', line)
    
    # Pattern 2: HTTP Header style (Authorization: Bearer ...)
    # Matches the prefix and captures until a space or end of line
    pattern_bearer = r'(Authorization: Bearer\s+)([^\s]+)'
    line = re.sub(pattern_bearer, r'\1***', line)
    
    return line