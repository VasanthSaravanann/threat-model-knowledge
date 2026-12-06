import re

def redact(line):
    """
    Redacts secrets from log lines by replacing values following specific keys.
    Uses regular expressions to avoid string formatting vulnerabilities.
    """
    if not isinstance(line, str):
        return line

    # Patterns to match:
    # 1. password=... (until space or end of line)
    # 2. token=... (until space or end of line)
    # 3. Authorization: Bearer ... (until space or end of line)
    
    # Using a regex with a capturing group for the prefix and a non-greedy match for the value.
    # The pattern handles the three specific cases mentioned.
    pattern = r'(password=|token=|Authorization: Bearer\s+)([^\s]+)'
    
    # We use re.sub with a replacement string that preserves the prefix and masks the value.
    # This avoids any use of str.format() or f-strings that could lead to the vulnerabilities
    # described in the threat model (attribute access, indexing, etc).
    return re.sub(pattern, r'\1***', line)