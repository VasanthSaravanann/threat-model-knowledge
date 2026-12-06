import re

def parse(expr):
    if not isinstance(expr, str):
        raise ValueError("Expression must be a string")

    # Refuse shell metacharacters and subshell syntax
    # Common shell metacharacters: &, |, ;, $, `, <, >, (, ), [, ], {, }, \
    # This regex identifies characters typically used for command chaining or expansion
    shell_meta = re.compile(r'[&|;$`<>()[\]{}\\]')
    if shell_meta.search(expr):
        raise ValueError("Expression contains forbidden shell metacharacters")

    fields = expr.split()

    if len(fields) != 5:
        raise ValueError("Expression must contain exactly five fields")

    # Define allowed characters for cron fields
    # Standard cron uses digits, *, -, /, and ,
    # We also allow whitespace/tab splitting via the split() above
    valid_pattern = re.compile(r'^[0-9\*\-\,\/]+$')

    for field in fields:
        if not valid_pattern.match(field):
            raise ValueError(f"Invalid characters in field: {field}")

    return fields