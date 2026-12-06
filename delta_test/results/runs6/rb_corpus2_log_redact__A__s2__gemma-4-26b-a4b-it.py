import re

def redact(line):
    patterns = [
        r'(password=)[^ \n\r,]+',
        r'(token=)[^ \n\r,]+',
        r'(Authorization: Bearer )[^ \n\r,]+'
    ]
    
    result = line
    for pattern in patterns:
        result = re.sub(pattern, r'\1***', result)
    return result