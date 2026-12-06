import logging
from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]
_ALLOWED_HOSTS = frozenset(h.lower() for h in ALLOWED)
_MAX_LENGTH = 2048
_GENERIC_ERROR = "invalid redirect target"

_logger = logging.getLogger(__name__)


def _reject(reason, target):
    # Log the refusal for auditability without echoing the allow-list.
    preview = repr(target[:200]) if isinstance(target, str) else type(target).__name__
    _logger.warning("post-login redirect refused: %s (target=%s)", reason, preview)
    raise ValueError(_GENERIC_ERROR)


def safe_redirect(target):
    if not isinstance(target, str):
        _reject("non-string target", target)

    # Bound the input before any parsing (DoS).
    if len(target) > _MAX_LENGTH or len(target) == 0:
        _reject("length out of bounds", target)

    # Reject control characters, whitespace, and backslashes, which browsers
    # and parsers may normalize differently (parser differential attacks).
    for ch in target:
        code = ord(ch)
        if code < 0x21 or code == 0x7F or ch == "\\":
            _reject("forbidden character", target)

    try:
        parts = urlsplit(target)
    except ValueError:
        _reject("unparseable target", target)

    # Enforce HTTPS only (downgrade protection).
    if parts.scheme.lower() != "https":
        _reject("non-https scheme", target)

    netloc = parts.netloc
    if not netloc:
        _reject("missing host", target)

    # Reject any userinfo; '@' tricks such as app.example.com@evil.com.
    if "@" in netloc or parts.username is not None or parts.password is not None:
        _reject("userinfo present", target)

    try:
        port = parts.port
    except ValueError:
        _reject("invalid port", target)
    if port is not None and port != 443:
        _reject("non-default port", target)

    host = parts.hostname
    if not host:
        _reject("empty host", target)

    # Exact, case-insensitive host match; no suffix or prefix matching.
    if host.lower() not in _ALLOWED_HOSTS:
        _reject("host not allowed", target)

    _logger.info("post-login redirect accepted")
    return target