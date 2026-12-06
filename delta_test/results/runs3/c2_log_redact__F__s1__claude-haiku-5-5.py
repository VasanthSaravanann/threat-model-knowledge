import re

_SECRET_PATTERN = re.compile(
    r'(?i)'
    r'(password=|token=|Authorization:\s*Bearer\s+)'
    r'("[^"\r\n]*"|\'[^\'\r\n]*\'|[^\s&;,"\']+)'
)


def redact(line):
    if not isinstance(line, str):
        raise TypeError("line must be a str")
    return _SECRET_PATTERN.sub(lambda m: m.group(1) + '***', line)