import re

def parse(expr):
    """
    Parses a five-field cron expression.
    
    Addresses security concerns:
    - Spoofing (Unicode): Uses strict ASCII-only regex to prevent lookalike character bypasses.
    - Tampering (Whitespace): Uses strict split and regex to prevent boundary manipulation.
    - Denial of Service: Implements strict length limits to prevent memory/CPU exhaustion.
    - Information Disclosure: Returns generic error messages to avoid leaking validation logic.
    - Elevation of Privilege: Returns only validated, sanitized strings.
    """
    
    # DOS Protection: Limit input length to prevent excessive memory/CPU usage
    if not isinstance(expr, str) or len(expr) > 100:
        raise ValueError("Invalid input")

    # Spoofing/Tampering Protection: 
    # Use strict ASCII-only regex to prevent Unicode/lookalike character injection.
    # Ensure we only accept standard whitespace and standard characters.
    # The regex defines allowed characters for each cron field: 
    # digits, *, -, /, and ,
    field_pattern = re.compile(r"^[0-9\*\-\/,]+$")
    
    # Split by single space to prevent unusual whitespace tampering
    fields = expr.split(' ')
    
    if len(fields) != 5:
        raise ValueError("Invalid input")

    sanitized_fields = []
    
    for field in fields:
        # Validate field contains only allowed ASCII characters
        if not field_pattern.match(field):
            raise ValueError("Invalid input")
        
        # Additional length check per field to prevent DoS
        if len(field) > 15:
            raise ValueError("Invalid input")
            
        sanitized_fields.append(field)

    # Note: This function validates syntax/format. 
    # Range validation (e.g., 0-59 for minutes) is typically handled by the scheduler.
    # Returning a new list of strings ensures the original input cannot be mutated 
    # to affect the returned object (Tampering protection).
    return sanitized_fields