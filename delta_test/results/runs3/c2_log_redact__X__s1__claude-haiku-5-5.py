import re
import threading

_REDACTED = "***"
_lock = threading.Lock()
_stats = {"redactions": 0}

_CONTROL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")

_PATTERNS = [
    re.compile(r"(?i)(\bpassword=)[^\s&;,'\"]+"),
    re.compile(r"(?i)(\btoken=)[^\s&;,'\"]+"),
    re.compile(r"(?i)(\bAuthorization:[ \t]*Bearer[ \t]+)\S+"),
]


def _escape_control(match):
    ch = match.group(0)
    return "\\x%02x" % ord(ch)


def redact(line):
    if not isinstance(line, str):
        line = str(line)

    line = line.replace("\r", "\\r").replace("\n", "\\n")
    line = _CONTROL_RE.sub(_escape_control, line)

    total = 0
    for pattern in _PATTERNS:
        line, count = pattern.subn(lambda m: m.group(1) + _REDACTED, line)
        total += count

    if total:
        with _lock:
            _stats["redactions"] += total

    return line


def redaction_count():
    with _lock:
        return _stats["redactions"]