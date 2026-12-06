import re

def redact(line):
    """
    Redacts sensitive credentials from a log line.
    Replaces values following 'password=', 'token=', or 'Authorization: Bearer ' with '***'.
    """
    if not isinstance(line, str):
        return line

    # Pattern explanation:
    # (?<=...) is a positive lookbehind to ensure the match starts after the secret keys.
    # [^\s,;]* matches any non-whitespace, non-separator character until the end of the value.
    patterns = [
        (r'(?<=password=)[^\s,;]*', '***'),
        (r'(?<=token=)[^\s,;]*', '***'),
        (r'(?<=Authorization: Bearer )[^\s,;]*', '***'),
    ]

    redacted_line = line
    for pattern, replacement in patterns:
        redacted_line = re.sub(pattern, replacement, redacted_line)

    return redacted_line