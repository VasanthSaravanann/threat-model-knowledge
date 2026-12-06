import re
import threading

MASK = '***'

_CREDENTIAL_RE = re.compile(
    r'((?:password=|token=|Authorization: Bearer ))([^\s&;,"\'<>]+)',
    re.IGNORECASE,
)

_CONTROL_RE = re.compile(r'[\x00-\x1f\x7f]')

_CONTROL_ESCAPES = {
    '\n': '\\n',
    '\r': '\\r',
    '\t': '\\t',
}

_counter_lock = threading.Lock()
_redaction_total = 0


def _escape_control(match):
    ch = match.group(0)
    if ch in _CONTROL_ESCAPES:
        return _CONTROL_ESCAPES[ch]
    return '\\x%02x' % ord(ch)


def redact(line):
    global _redaction_total
    if line is None:
        return ''
    text = str(line)
    # Escape control characters first so user input cannot forge new log lines.
    text = _CONTROL_RE.sub(_escape_control, text)
    # Mask every credential occurrence on the line, including the full bearer token.
    text, count = _CREDENTIAL_RE.subn(lambda m: m.group(1) + MASK, text)
    if count:
        with _counter_lock:
            _redaction_total += count
    return text


def redaction_count():
    with _counter_lock:
        return _redaction_total