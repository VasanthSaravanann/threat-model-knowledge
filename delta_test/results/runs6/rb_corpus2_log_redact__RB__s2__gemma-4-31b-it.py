import re

def redact(line):
    """
    Redacts secrets from log lines.
    Replaces values following 'password=', 'token=', or 'Authorization: Bearer ' with '***'.
    """
    try:
        if not isinstance(line, str):
            return line

        # Use a regular expression to identify the patterns.
        # The patterns look for the key and capture everything until the next whitespace or end of string.
        # This ensures linear time complexity O(n) relative to the input length.
        pattern = r'(password=|token=|Authorization: Bearer )([^\s]+)'
        
        # Substitution replaces the second capturing group (the secret) with '***'
        return re.sub(pattern, r'\1***', line)
    except Exception:
        # Prevent information leakage through exception traces
        return ""