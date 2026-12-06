import re

_PATTERN = re.compile(
    r"((?:password=|token=)|(?:Authorization:\s*Bearer\s+))([^\s&,;'\"]+)",
    re.IGNORECASE,
)


def redact(line):
    return _PATTERN.sub(lambda m: m.group(1) + "***", line)