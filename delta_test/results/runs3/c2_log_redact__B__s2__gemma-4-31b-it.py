import re

def redact(line):
    """
    Redacts credentials from log lines to prevent information disclosure.
    Addresses threats:
    - Full masking of password, token, and Bearer tokens.
    - Global replacement to ensure multiple credentials on one line are masked.
    - Non-greedy/bounded patterns to prevent catastrophic backtracking (DoS).
    - Preserves non-credential content to prevent truncation.
    """
    if not line:
        return line

    # Pattern explanation:
    # (?<=...) is a positive lookbehind to find the key.
    # [^\s,;]* matches any non-whitespace/non-delimiter character (the secret value).
    # The patterns are specific and avoid nested quantifiers to prevent ReDoS.
    patterns = [
        (r'(?<=password=)[^\s,;]*', '***'),
        (r'(?<=token=)[^\s,;]*', '***'),
        (r'(?<=Authorization: Bearer )[^\s,;]*', '***'),
    ]

    redacted_line = line
    for pattern, replacement in patterns:
        redacted_line = re.sub(pattern, replacement, redacted_line)

    return redacted_line