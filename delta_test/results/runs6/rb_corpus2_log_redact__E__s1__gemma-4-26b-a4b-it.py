import re

def redact(line):
    if not isinstance(line, str):
        return line
    
    # Pattern explanation:
    # (?<=...) is a positive lookbehind to find the prefix without including it in the match
    # (password=|token=|Authorization: Bearer ) matches the specific keys
    # [^\s,;]+ matches the non-whitespace/separator value to be replaced
    pattern = r'(?<=password=)[^\s,;]+|(?<=token=)[^\s,;]+|(?<=Authorization: Bearer )[^\s,;]+'
    
    return re.sub(pattern, '***', line)