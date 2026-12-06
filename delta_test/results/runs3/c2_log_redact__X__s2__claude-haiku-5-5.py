import re
import threading

REDACTION_MASK = "***"
redaction_count = 0
_count_lock = threading.Lock()

# Linear-time pattern: each alternative begins with a fixed literal and the
# value is a single character class with no nested or overlapping quantifiers,
# so matching cannot backtrack catastrophically. The value class stops at
# whitespace and common delimiters but includes '.', so every segment of a
# JWT-style bearer token is covered.
_SENSITIVE = re.compile(
    r"(?i)(password=|token=|Authorization:[ \t]+Bearer[ \t]+)([^\s&;,'\"]+)"
)

# Escape control characters (including CR/LF) so user input cannot forge
# additional log lines or inject terminal escape sequences.
_CONTROL = re.compile(r"[\x00-\x1f\x7f]")


def _escape_control(match):
    return "\\x%02x" % ord(match.group(0))


def _mask(match):
    return match.group(1) + REDACTION_MASK


def redact(line):
    global redaction_count
    text = _CONTROL.sub(_escape_control, str(line))
    result, count = _SENSITIVE.subn(_mask, text)
    if count:
        with _count_lock:
            redaction_count += count
    return result