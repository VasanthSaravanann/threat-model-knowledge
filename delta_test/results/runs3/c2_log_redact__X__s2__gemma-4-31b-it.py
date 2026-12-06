import re

def redact(line):
    """
    Redacts secrets from log lines.
    Addresses threat model:
    - Prevents information disclosure by masking all occurrences (not just the first).
    - Avoids catastrophic backtracking by using non-greedy/specific matching.
    - Prevents truncation by replacing only the secret value.
    """
    if not isinstance(line, str):
        return line

    # Patterns to identify the start of a secret
    # 1. password=...
    # 2. token=...
    # 3. Authorization: Bearer ...
    # We use a non-capturing group for the keys and a capturing group for the value.
    # The value is matched until a space, comma, or end of line to prevent over-redaction.
    pattern = r'(password=|token=|Authorization: Bearer\s+)([^\s,]+)'
    
    # re.sub replaces all occurrences by default, addressing the 'only first credential' threat.
    # The replacement string \1*** keeps the key and masks the value.
    return re.sub(pattern, r'\1***', line)