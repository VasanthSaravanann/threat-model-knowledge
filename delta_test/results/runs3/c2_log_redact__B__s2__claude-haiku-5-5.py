import re
import threading

_CREDENTIAL_RE = re.compile(
    r"(?i)(password=|token=|Authorization: Bearer )([^\s&;,\"']+)"
)

_lock = threading.Lock()
_redaction_count = 0


def _mask(match):
    return match.group(1) + "***"


def redact(line):
    """Return line with every credential value masked as '***'.

    Covers all occurrences of password=, token= and 'Authorization: Bearer '
    values, including the full bearer token. The line is never truncated.
    Each redaction is counted and can be read via redaction_count().
    """
    global _redaction_count
    if not isinstance(line, str):
        raise TypeError("line must be a str")
    result, n = _CREDENTIAL_RE.subn(_mask, line)
    if n:
        with _lock:
            _redaction_count += n
    return result


def redaction_count():
    """Return the total number of credential values redacted so far."""
    with _lock:
        return _redaction_count