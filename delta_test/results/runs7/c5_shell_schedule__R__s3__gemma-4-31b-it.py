import re

def parse(expr):
    if not isinstance(expr, str):
        raise ValueError("Expression must be a string")

    # Refuse shell metacharacters and subshell syntax
    # Disallow characters commonly used for command injection or shell expansion
    # Metacharacters: ; & | < > ` $ ( ) { } [ ] * ? ~ ' " \
    # While * and ? are used in cron, the requirement specifically says "refuse shell metacharacters"
    # and "refuse subshell syntax". In a strict security context for a "cron-style" string,
    # we must ensure the input is strictly alphanumeric or specific cron symbols.
    
    # Allowed characters: digits, letters, *, /, ,, -, and spaces.
    # This effectively blocks all shell metacharacters and subshell syntax.
    if re.search(r"[;`$()\{\}\[\]\|<>&'\"\\~]", expr):
        raise ValueError("Shell metacharacters or subshell syntax detected")

    fields = expr.split()

    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five fields")

    # Basic validation of cron characters to ensure no hidden shell symbols
    # are smuggled in via other means.
    valid_chars = re.compile(r"^[a-zA-Z0-9\*\/\,\-]+$")
    for field in fields:
        if not valid_chars.match(field):
            raise ValueError(f"Invalid characters in field: {field}")

    return fields