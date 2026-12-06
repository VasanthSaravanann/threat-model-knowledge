import re

_PATTERN = re.compile(
    r'(password=|token=|Authorization: Bearer )(\S+)',
    re.IGNORECASE,
)


def redact(line):
    if not isinstance(line, str):
        raise TypeError("line must be a str")
    return _PATTERN.sub(lambda m: m.group(1) + '***', line)