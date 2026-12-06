import logging
import re

__all__ = ["redact"]

_logger = logging.getLogger(__name__)

_MASK = "***"

# Each pattern captures a fixed prefix in group 1 and the secret value in group 2.
# Value classes exclude whitespace and common delimiters, and contain no nested
# quantifiers, so matching is linear and cannot backtrack catastrophically.
_PATTERNS = (
    re.compile(r"(password=)([^\s&;,'\"]+)", re.IGNORECASE),
    re.compile(r"(token=)([^\s&;,'\"]+)", re.IGNORECASE),
    re.compile(r"(Authorization:[ \t]+Bearer[ \t]+)([^\s&;,'\"]+)", re.IGNORECASE),
)


def _mask(match):
    # Build the replacement by concatenation only. The secret value is never
    # passed to str.format, never indexed, and never rendered through __format__.
    return match.group(1) + _MASK


def redact(line):
    """Return ``line`` with credential values replaced by '***'.

    Values following 'password=', 'token=' or 'Authorization: Bearer ' are masked.
    The input must be a str; other types are rejected rather than coerced.
    Only the number of redactions is logged, never the values themselves.
    """
    if not isinstance(line, str):
        raise TypeError("redact() expects a str, got %s" % type(line).__name__)

    result = line
    total = 0
    for pattern in _PATTERNS:
        result, count = pattern.subn(_mask, result)
        total += count

    if total:
        _logger.info("redacted %d credential value(s) from log line", total)

    return result