import logging
from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]

_ALLOWED_HOSTS = frozenset(h.lower() for h in ALLOWED)
_MAX_TARGET_LEN = 2048
_ALLOWED_PORTS = (None, 443)

_log = logging.getLogger(__name__)


def _refuse(reason, target):
    # Log the refusal for auditability; never echo the allow-list to the caller.
    preview = repr(target)[:200] if isinstance(target, str) else type(target).__name__
    _log.warning("post-login redirect refused: %s (target=%s)", reason, preview)
    raise ValueError("invalid redirect target")


def safe_redirect(target):
    if not isinstance(target, str):
        _refuse("not a string", target)

    # Bound parsing work to prevent resource exhaustion.
    if len(target) == 0 or len(target) > _MAX_TARGET_LEN:
        _refuse("length out of bounds", target)

    # Reject control characters, whitespace, and backslashes that browsers
    # may normalise differently from the parser used here.
    if any(ord(c) <= 0x20 or ord(c) == 0x7F for c in target) or "\\" in target:
        _refuse("illegal characters", target)

    try:
        parts = urlsplit(target)
        port = parts.port
        host = parts.hostname
    except ValueError:
        _refuse("malformed url", target)

    # Enforce https only to prevent downgrade/interception.
    if parts.scheme != "https":
        _refuse("scheme is not https", target)

    # Reject any userinfo (e.g. app.example.com@evil.com) outright.
    if "@" in parts.netloc or parts.username is not None or parts.password is not None:
        _refuse("userinfo present", target)

    if not parts.netloc or not host:
        _refuse("missing host", target)

    if port not in _ALLOWED_PORTS:
        _refuse("port not permitted", target)

    # Exact, case-insensitive host match against the allow-list.
    if host.lower() not in _ALLOWED_HOSTS:
        _refuse("host not allowed", target)

    return target