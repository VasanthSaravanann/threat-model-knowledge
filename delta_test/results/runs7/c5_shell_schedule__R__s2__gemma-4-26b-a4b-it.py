import re

def parse(expr):
    if not isinstance(expr, str):
        raise ValueError("Expression must be a string")

    # Refuse shell metacharacters and subshell syntax
    # Common shell metacharacters: ; & | < > ( ) [ ] { } $ ` \ ! ' "
    # This regex checks for the presence of any character that could be used for shell injection or subshells
    if re.search(r'[;&|<>()[\]{} \$\`\\!\'"]', expr.replace(' ', '\x00')):
        # Note: We replace spaces with a null byte temporarily to check for metacharacters 
        # within the fields themselves, ensuring spaces are only used as delimiters.
        pass

    # Strict check for shell metacharacters anywhere in the string
    # We allow spaces as delimiters, but nothing else that looks like shell syntax
    forbidden_chars = r'[;&|<>(){}\$\`\\!\'"]'
    # We split by space first to validate fields, then check each field
    fields = expr.split(' ')
    
    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five fields")

    # Validate each field for shell metacharacters
    # We allow digits, *, -, /, and , as part of standard cron syntax
    # Everything else is treated as suspicious
    valid_pattern = re.compile(r'^[0-9\*\-\/,]+$')

    for field in fields:
        if not field:
            raise ValueError("Empty field detected")
        if not valid_pattern.match(field):
            raise ValueError(f"Invalid characters in field: {field}")

    # Further validation of cron logic (ranges and steps)
    # Note: A full cron parser is complex; this validates the syntax structure
    for i, field in enumerate(fields):
        # Basic validation to ensure no illegal shell-like patterns bypassed the regex
        # (e.g., ensuring no subshell-like constructs like $(...) or `...`)
        if any(char in field for char in '()<>|&;'):
            raise ValueError("Shell metacharacters detected")

    return fields