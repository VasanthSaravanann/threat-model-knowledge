import re

def redact(line):
    if not isinstance(line, str):
        return line
    
    # Patterns use non-greedy matching and atomic-like behavior to prevent backtracking.
    # We use a single pass with re.sub to ensure all occurrences are replaced.
    # 1. password=[^ ]* (matches until space or end of string)
    # 2. token=[^ ]*
    # 3. Authorization: Bearer [^ ]*
    
    patterns = [
        r'(password=)[^ ]*',
        r'(token=)[^ ]*',
        r'(Authorization: Bearer )[^ ]*'
    ]
    
    combined_pattern = re.compile('|'.join(patterns))
    
    def replace_func(match):
        # The match object contains groups. We find the group that actually matched.
        # Group 1 is password, Group 2 is token, Group 3 is Bearer.
        # We return the prefix (the captured group) + the mask.
        for i in range(1, len(match.groups()) + 1):
            if match.group(i) is not None:
                return match.group(i) + '***'
        return '***'

    return combined_pattern.sub(replace_func, line)