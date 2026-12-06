import re

_PATTERN = re.compile(
    r"(?P<prefix>password=|token=|Authorization:\s*Bearer\s+)"
    r"(?P<value>\"[^\"]*\"|'[^']*'|[^\s&;,]+)",
    re.IGNORECASE,
)


def redact(line):
    return _PATTERN.sub(lambda m: m.group("prefix") + "***", line)