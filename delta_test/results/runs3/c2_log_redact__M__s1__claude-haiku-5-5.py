import logging
import re

__all__ = ["redact"]

_LOG = logging.getLogger(__name__)

MAX_LINE_LENGTH = 65536
MASK = "***"

_VALUE = r"[^\s&,;\"']+"

_PATTERNS = (
    re.compile(r"(?<![A-Za-z0-9_])(password=)" + _VALUE, re.IGNORECASE),
    re.compile(r"(?<![A-Za-z0-9_])(token=)" + _VALUE, re.IGNORECASE),
    re.compile(r"(Authorization:[ \t]*Bearer[ \t]+)[^\s\"']+", re.IGNORECASE),
)


def _mask(match):
    # Only the fixed prefix captured by the pattern is reused; the secret
    # value is never echoed. No str.format or template evaluation is used.
    return match.group(1) + MASK


def redact(line):
    if not isinstance(line, str):
        raise TypeError("line must be str")
    if len(line) > MAX_LINE_LENGTH:
        # Refuse rather than pass through unredacted content.
        raise ValueError("line exceeds maximum length")

    result = line
    total = 0
    for pattern in _PATTERNS:
        result, count = pattern.subn(_mask, result)
        total += count

    if total:
        # Record that redaction occurred (count only, never the values).
        _LOG.info("redacted %d credential value(s)", total)
    return result