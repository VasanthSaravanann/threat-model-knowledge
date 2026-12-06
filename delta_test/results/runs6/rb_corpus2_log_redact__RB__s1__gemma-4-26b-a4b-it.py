import re

def redact(line):
    if not isinstance(line, str):
        return ""
    
    # Limit input size to prevent memory exhaustion (e.g., 1MB)
    if len(line) > 1048576:
        line = line[:1048576]

    # Patterns to match the target keys and capture the value until the next whitespace or end of string
    # Using non-capturing groups for the keys and capturing the value
    patterns = [
        r'(password=)\S*',
        r'(token=)\S*',
        r'(Authorization: Bearer )\S*'
    ]
    
    # Combine patterns into a single regex for efficient single-pass scanning
    # We use a lookbehind-like approach by capturing the prefix and replacing the whole match
    combined_pattern = re.compile(r'(password=|token=|Authorization: Bearer )\S*')

    def replace_func(match):
        # The match includes the prefix and the secret. 
        # We return the prefix + '***'
        # To ensure constant time relative to input length, we use fixed-length replacement
        prefix = match.group(1)
        return f"{prefix}***"

    try:
        return combined_pattern.sub(replace_func, line)
    except Exception:
        # Ensure no information leaks via error messages
        return ""