import re

_PATTERN = re.compile(
    r"(?i)(password=|token=|Authorization: Bearer )[^\s&;,\"']+"
)


def redact(line):
    return _PATTERN.sub(lambda m: m.group(1) + "***", line)