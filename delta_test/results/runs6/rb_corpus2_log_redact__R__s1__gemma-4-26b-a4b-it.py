import re

def redact(line):
    """
    Redacts secrets from a log line.
    Replaces values following 'password=', 'token=', or 'Authorization: Bearer ' with '***'.
    """
    if not isinstance(line, str):
        raise TypeError("Input must be a string")

    # Pattern explanation:
    # (?<=...) is a positive lookbehind to ensure we only replace the value, not the key.
    # 1. password=([^ \n\r\t]+) -> matches non-whitespace characters after password=
    # 2. token=([^ \n\r\t]+)   -> matches non-whitespace characters after token=
    # 3. Authorization: Bearer ([^ \n\r\t]+) -> matches non-whitespace characters after Bearer
    
    # We use a single regex with OR branches. 
    # Since lookbehinds must be fixed width in some engines, but Python's 're' 
    # supports fixed-width, we use specific patterns.
    
    patterns = [
        r'(?<=password=)[^ \n\r\t]+',
        r'(?<=token=)[^ \n\r\t]+',
        r'(?<=Authorization: Bearer )[^ \n\r\t]+'
    ]
    
    combined_pattern = '|'.join(patterns)
    
    return re.sub(combined_pattern, '***', line)