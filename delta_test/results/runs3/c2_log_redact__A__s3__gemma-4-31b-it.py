import re

def redact(line):
    # Patterns to look for: password=, token=, or Authorization: Bearer 
    # We use a regex that matches the key and captures everything until the next 
    # whitespace or end of string to ensure we only mask the value.
    
    # Pattern 1: password=VALUE or token=VALUE
    line = re.sub(r'(password|token)=([^\s]+)', r'\1=***', line)
    
    # Pattern 2: Authorization: Bearer VALUE
    line = re.sub(r'(Authorization: Bearer\s+)([^\s]+)', r'\1***', line)
    
    return line