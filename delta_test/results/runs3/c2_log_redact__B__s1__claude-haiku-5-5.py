import logging
import re
import threading

_logger = logging.getLogger(__name__)
_lock = threading.Lock()
_redaction_total = 0

# Each alternative has a fixed literal prefix followed by a single linear
# character-class run, so matching is linear and cannot backtrack catastrophically.
# The value run covers the whole credential, including any dotted or middle
# segments, and stops only at whitespace or common delimiters.
_PATTERN = re.compile(
    r"(password=|token=|Authorization:[ \t]*Bearer[ \t]+)"
    r"[^\s,;&\"']+",
    re.IGNORECASE,
)


def _mask(match):
    return match.group(1) + "***"


def redact(line):
    """Return the line with credential values replaced by '***'.

    Every occurrence on the line is masked. The line is never truncated.
    Each redaction is counted and recorded in the log.
    """
    global _redaction_total
    if not isinstance(line, str):
        raise TypeError("line must be a str")

    result, count = _PATTERN.subn(_mask, line)

    if count:
        with _lock:
            _redaction_total += count
        _logger.info("redacted %d credential value(s)", count)

    return result


def redaction_total():
    """Return the total number of credential values redacted so far."""
    with _lock:
        return _redaction_total