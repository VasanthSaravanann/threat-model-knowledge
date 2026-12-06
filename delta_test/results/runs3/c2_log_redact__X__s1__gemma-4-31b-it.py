import re

def redact(line):
    """
    Redacts credentials from a log line.
    Addresses the following threat model concerns:
    - Information disclosure: Masks all occurrences of password, token, and bearer tokens.
    - Denial of Service: Uses non-backtracking, non-greedy regex patterns to prevent catastrophic backtracking.
    - Tampering: Returns the full line without truncation.
    """
    if not isinstance(line, str):
        return line

    # Pattern explanation:
    # (?<=...) is a positive lookbehind to find the key without consuming it.
    # [^\s,;]* matches any non-whitespace/non-delimiter character (the secret value).
    # We use a list of patterns to ensure all specified keys are covered.
    patterns = [
        r'(?<=password=)[^\s,;]*',
        r'(?<=token=)[^\s,;]*',
        r'(?<=Authorization: Bearer )[^\s,;]*'
    ]
    
    combined_pattern = '|'.join(patterns)
    
    # re.sub replaces all occurrences, preventing the "only first credential masked" leak.
    return re.sub(combined_pattern, '***', line)