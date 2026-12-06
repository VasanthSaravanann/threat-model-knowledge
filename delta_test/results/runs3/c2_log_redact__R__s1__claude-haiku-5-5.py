import re

_KV_PATTERN = re.compile(r'((?:password|token)=)[^\s&;,\'"]+', re.IGNORECASE)
_BEARER_PATTERN = re.compile(r'(Authorization: Bearer )\S+', re.IGNORECASE)


def redact(line):
    if not isinstance(line, str):
        raise TypeError("line must be a str")
    masked = _KV_PATTERN.sub(lambda m: m.group(1) + "***", line)
    masked = _BEARER_PATTERN.sub(lambda m: m.group(1) + "***", masked)
    return masked