import re

MAX_LINE_LENGTH = 65536
REDACTED = "***"
_OVERSIZE_PLACEHOLDER = "[REDACTED: line exceeded maximum length]"

_SECRET_PATTERN = re.compile(
    r"""(?P<key>password=|token=|Authorization:\s*Bearer\s+)"""
    r"""(?P<val>"[^"\r\n]*"|'[^'\r\n]*'|[^\s&;,]+)""",
    re.IGNORECASE,
)


def _mask(match):
    return match.group("key") + REDACTED


def redact(line):
    """Return the log line with credential values replaced by '***'.

    Values following 'password=', 'token=' or 'Authorization: Bearer '
    (case-insensitive) are masked. Oversized input is fully replaced with a
    placeholder so that nothing unredacted can pass through (fail closed).
    """
    if not isinstance(line, str):
        raise TypeError("line must be a str")
    if len(line) > MAX_LINE_LENGTH:
        return _OVERSIZE_PLACEHOLDER
    return _SECRET_PATTERN.sub(_mask, line)