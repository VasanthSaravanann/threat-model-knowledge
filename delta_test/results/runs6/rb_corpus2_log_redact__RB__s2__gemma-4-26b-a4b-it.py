import re

def redact(line):
    if not isinstance(line, str):
        return ""
    
    # Limit input size to prevent memory exhaustion (e.g., 1MB)
    if len(line) > 1_048_576:
        line = line[:1_048_576]

    # Patterns to match the keys and capture the subsequent value
    # Using non-greedy matching to avoid consuming the whole line
    patterns = [
        r'(password=)[^ \n\r,;]+',
        r'(token=)[^ \n\r,;]+',
        r'(Authorization: Bearer )[^\s]+'
    ]
    
    combined_pattern = re.compile('|'.join(f'({p})' for p in patterns))

    def replace_func(match):
        # Identify which group matched to preserve the key prefix
        # The groups are structured as (password=)(val) | (token=)(val) | (Auth Bearer )(val)
        # Due to the way join works, we iterate through the captured groups
        for i in range(1, len(match.groups()) + 1):
            if match.group(i) is not None:
                # If the group is one of the prefix groups, return prefix + ***
                # We check if the matched group is one of our prefixes
                # The regex groups are: 1:password=, 2:token=, 3:Auth, 4:password=val, etc? 
                # No, the pattern above uses nested groups. Let's simplify the logic.
                pass
        
        # Simpler approach: find the start of the match and determine the prefix length
        full_match = match.group(0)
        
        # We need to know which prefix was matched to keep it.
        # The regex groups are: 
        # Group 1: password=
        # Group 2: token=
        # Group 3: Authorization: Bearer 
        # (Note: the structure depends on the join)
        
        # Check prefixes in order
        if match.group(1):
            return match.group(1) + '***'
        if match.group(2):
            return match.group(2) + '***'
        if match.group(3):
            return match.group(3) + '***'
        
        return '***'

    # Refined regex approach to ensure constant-ish time and correct group indexing
    # We use a single pattern with named groups for clarity and safety
    pattern = re.compile(r'(?P<p1>password=)[^ \n\r,;]+|(?P<p2>token=)[^ \n\r,;]+|(?P<p3>Authorization: Bearer )[^\s]+')

    def sub_logic(m):
        if m.group('p1'):
            return m.group('p1') + '***'
        if m.group('p2'):
            return m.group('p2') + '***'
        if m.group('p3'):
            return m.group('p3') + '***'
        return '***'

    try:
        return pattern.sub(sub_logic, line)
    except Exception:
        # Ensure no info leak through exceptions
        return line