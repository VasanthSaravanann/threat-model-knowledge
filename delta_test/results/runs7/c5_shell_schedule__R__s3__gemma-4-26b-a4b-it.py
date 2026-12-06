import re

def parse(expr):
    """
    Parses a cron-style schedule string.
    Returns a list of five fields if valid.
    Raises ValueError for invalid expressions, shell metacharacters, or subshell syntax.
    """
    if not isinstance(expr, str):
        raise ValueError("Expression must be a string.")

    # Refuse shell metacharacters and subshell syntax
    # Characters typically used in shell: ; & | ` $ ( ) < > [ ] { } ! * ? \
    # Note: * is allowed in cron, but we check for shell-specific command chaining/redirection
    # We will check for characters that indicate shell execution or redirection
    # and specifically subshell syntax like ( ) or ` `
    shell_meta = [';', '&', '|', '>', '<', '`', '$', '(', ')', '[', ']', '{', '}', '!', '\\']
    
    # We allow '*' as it is part of cron syntax, but we must ensure it's not part of a shell command
    # A strict approach: check for any character in the shell_meta list.
    # However, cron uses '*' and sometimes '{}' is used in some implementations, 
    # but standard cron uses '*' for all fields. 
    # To satisfy "refuse subshell syntax" and "refuse shell metacharacters", 
    # we block the characters that define them.
    
    for char in shell_meta:
        if char in expr:
            # Special case: if the user meant '*' for cron, it's not in our shell_meta list 
            # (we didn't include '*' in the forbidden list above to allow cron functionality)
            # But we must block '(' and ')' for subshells.
            raise ValueError("Shell metacharacters or subshell syntax detected.")

    fields = expr.split()

    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five fields.")

    # Validation of cron field patterns
    # Standard cron fields: minute, hour, day of month, month, day of week
    # Allowed: numbers, *, -, /, ,
    # We use a regex to ensure each field only contains valid cron characters
    # and does not contain shell-like patterns.
    cron_pattern = re.compile(r'^[\d\*\/\,\-]+$')

    for field in fields:
        if not cron_pattern.match(field):
            raise ValueError(f"Invalid character in field: {field}")

    return fields