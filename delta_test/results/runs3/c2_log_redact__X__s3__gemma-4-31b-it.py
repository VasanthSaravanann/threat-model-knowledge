import re

# Pre-compile regex to avoid catastrophic backtracking and improve performance.
# Using a non-greedy match and specific delimiters to prevent over-matching/truncation.
# The pattern uses a group for the key and a non-capturing group for the value.
# We use a lookbehind or a capturing group to identify the secret keys.
# To address "only the first credential is masked", we use re.sub (which replaces all occurrences).
# To prevent "catastrophic backtracking", we avoid nested quantifiers.
REDACT_PATTERN = re.compile(
    r'(password=|token=|Authorization: Bearer\s+)([^\s,;]+)',
    re.IGNORECASE
)

def redact(line):
    """
    Redacts credentials from a log line.
    Addresses threats:
    - Information disclosure: Masks passwords, tokens, and bearer tokens.
    - Multiple credentials: re.sub replaces all occurrences on the line.
    - Tampering: Returns the full line without truncation.
    - Denial of Service: Uses a linear-time regex pattern to avoid catastrophic backtracking.
    """
    if not line:
        return line
    
    # We replace the second capturing group (the secret value) with '***'
    # while preserving the key/prefix.
    return REDACT_PATTERN.sub(r'\1***', line)