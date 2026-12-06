import re

def redact(line):
    """
    Redacts secrets from log lines.
    Replaces values following 'password=', 'token=', or 'Authorization: Bearer ' with '***'.
    """
    try:
        # Limit input size to prevent memory exhaustion (DoS)
        if not isinstance(line, str) or len(line) > 1048576:
            return ""

        # Pattern matches the key and captures the value until a whitespace or end of string
        # Using a non-greedy approach to identify the secrets
        pattern = r'(password=|token=|Authorization: Bearer\s+)([^\s]+)'
        
        # The substitution replaces the second capturing group (the secret) with ***
        # re.sub is generally linear relative to input length
        return re.sub(pattern, r'\1***', line)
    except Exception:
        # Generic catch to prevent leaking information through exception traces
        return ""