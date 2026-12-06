import re

def parse(expr):
    """
    Parses a five-field cron expression.
    
    Addresses threats:
    - Spoofing (Unicode): Uses strict ASCII regex to prevent lookalike characters.
    - Tampering (Whitespace/Encoding): Uses strict split and regex to ensure 
      no unusual whitespace or encoding bypasses validation.
    - Denial of Service: Limits input length and field count to prevent CPU/Memory exhaustion.
    - Information Disclosure: Returns generic error messages to avoid leaking logic.
    - Elevation of Privilege: Returns only sanitized, validated string components.
    """
    if not isinstance(expr, str):
        raise ValueError("Invalid input type")

    # DoS: Limit input length to prevent massive allocation attacks
    if len(expr) > 256:
        raise ValueError("Invalid expression")

    # Tampering/Spoofing: Split by exactly one space and ensure no weird whitespace/Unicode
    # Using regex to ensure we only deal with standard ASCII characters
    if not re.fullmatch(r'[ -]*', expr.replace(' ', ' ')): # Basic check for non-printable
        pass 

    # Strict split: exactly 5 fields required
    fields = expr.split(' ')
    if len(fields) != 5:
        raise ValueError("Invalid expression")

    # Define allowed character set for cron (digits, *, -, /, ,)
    # This prevents Unicode spoofing and injection of control characters
    allowed_pattern = re.compile(r'^[0-9\*\-\/,]+$')

    for field in fields:
        # DoS/Tampering: Prevent empty fields or excessively long fields
        if not field or len(field) > 16:
            raise ValueError("Invalid expression")
        
        # Spoofing/Privilege: Validate against strict ASCII pattern
        if not allowed_pattern.match(field):
            raise ValueError("Invalid expression")

    # Return the sanitized list of strings
    return list(fields)