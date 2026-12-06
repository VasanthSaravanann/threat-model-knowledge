import re

_MAX_LINE_LENGTH = 65536
_OVERSIZE_PLACEHOLDER = "[REDACTED: line exceeds maximum length]"

_SECRET_RE = re.compile(
    r"(?i)"
    r"((?:password|token)=|Authorization:\s*Bearer\s+)"
    r"(\"[^\"]*\"?|'[^']*'?|[^\s&;,]+)"
)


def _mask(match):
    return match.group(1) + "***"


def redact(line):
    if not isinstance(line, str):
        raise TypeError("line must be a str")
    if len(line) > _MAX_LINE_LENGTH:
        return _OVERSIZE_PLACEHOLDER
    try:
        return _SECRET_RE.sub(_mask, line)
    except Exception:
        return _OVERSIZE_PLACEHOLDER