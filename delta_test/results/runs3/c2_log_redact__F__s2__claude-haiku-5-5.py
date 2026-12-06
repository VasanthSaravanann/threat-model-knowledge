import re

_SECRET_RE = re.compile(
    r"((?:password|token)=|Authorization:\s*Bearer\s+)[^\s&;,\"']+",
    re.IGNORECASE,
)


def redact(line):
    if not isinstance(line, str):
        raise TypeError("line must be a str")
    return _SECRET_RE.sub(lambda m: m.group(1) + "***", line)