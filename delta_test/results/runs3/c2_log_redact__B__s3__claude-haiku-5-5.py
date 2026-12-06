import re
import threading

_CREDENTIAL_RE = re.compile(
    r'(?i)(password=|token=|Authorization:[ \t]+Bearer[ \t]+)(\S+)'
)

_lock = threading.Lock()
_redaction_count = 0


def redact(line):
    global _redaction_count
    result, n = _CREDENTIAL_RE.subn(lambda m: m.group(1) + '***', line)
    if n:
        with _lock:
            _redaction_count += n
    return result


def redaction_count():
    with _lock:
        return _redaction_count