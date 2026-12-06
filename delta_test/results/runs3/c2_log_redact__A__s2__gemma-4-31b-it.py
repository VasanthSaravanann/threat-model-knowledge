import re

def redact(line):
    # Patterns to match:
    # 1. password=VALUE
    # 2. token=VALUE
    # 3. Authorization: Bearer VALUE
    # Values are captured until a space or end of string.
    
    # Handle key=value pairs
    line = re.sub(r'(password|token)=([^\s]*)', r'\1=***', line)
    
    # Handle Authorization Bearer
    line = re.sub(r'(Authorization: Bearer\s+)([^\s]*)', r'\1***', line)
    
    return line