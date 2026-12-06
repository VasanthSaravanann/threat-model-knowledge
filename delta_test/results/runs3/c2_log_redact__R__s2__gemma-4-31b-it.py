import re

def redact(line):
    """
    Redacts secrets from log lines.
    Replaces values following 'password=', 'token=', or 'Authorization: Bearer ' with '***'.
    """
    # Pattern explanation:
    # Lookbehind for the specific keys.
    # For password= and token=, it matches everything until the next whitespace or end of string.
    # For Authorization: Bearer , it matches everything until the next whitespace or end of string.
    
    # We use a regex that identifies the trigger phrase and captures the subsequent value.
    # Since lookbehinds in Python's 're' must be fixed-width, we use capturing groups and substitution.
    
    pattern = r'(password=|token=|Authorization: Bearer )([^\s]+)'
    
    def replace_func(match):
        return match.group(1) + '***'
    
    return re.sub(pattern, replace_func, line)