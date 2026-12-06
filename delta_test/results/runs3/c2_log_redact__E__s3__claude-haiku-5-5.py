import re

MAX_LINE_LENGTH = 65536
_REDACTED = "***"
_TOO_LONG_MESSAGE = "[REDACTED: line exceeds maximum length]"

_PATTERN = re.compile(
    r"(?i)(password=|token=|Authorization:\s*Bearer\s+)([^\s&;,'\"]+)"
)


def redact(line):
    if not isinstance(line, str):
        raise TypeError("line must be a str")
    if len(line) > MAX_LINE_LENGTH:
        return _TOO_LONG_MESSAGE
    return _PATTERN.sub(lambda m: m.group(1) + _REDACTED, line)