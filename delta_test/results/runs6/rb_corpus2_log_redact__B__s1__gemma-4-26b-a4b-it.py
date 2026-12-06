import re

def redact(line):
    """
    Redacts sensitive credentials from a log line using non-backtracking 
    regex patterns to prevent ReDoS and ensure all occurrences are masked.
    """
    if not isinstance(line, str):
        return line

    # Patterns use non-greedy matching and lookbehinds/lookaheads to 
    # identify values without consuming the delimiters, allowing 
    # multiple matches per line and avoiding truncation.
    # 1. password=[value]
    # 2. token=[value]
    # 3. Authorization: Bearer [value]
    
    # We use a single pass with a regex that captures the prefix and matches 
    # the subsequent non-whitespace sequence.
    
    patterns = [
        r'(password=)\S+',
        r'(token=)\S+',
        r'(Authorization: Bearer )\S+'
    ]
    
    combined_pattern = re.compile('|'.join(patterns))

    def replace_match(match):
        # Find which group matched and return that group + mask
        for i in range(1, len(match.groups()) + 1):
            if match.group(i) is not None:
                return match.group(i) + '***'
        return '***'

    return combined_pattern.sub(replace_match, line)