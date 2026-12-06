import logging
from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]

MAX_LENGTH = 2048
ALLOWED_HOSTS = frozenset(h.lower() for h in ALLOWED)
ALLOWED_PORTS = (None, 443)
GENERIC_ERROR = "invalid redirect target"

logger = logging.getLogger(__name__)


def _refuse(reason, target):
    preview = repr(target)[:200] if isinstance(target, str) else type(target).__name__
    logger.warning("post-login redirect refused: %s; target=%s", reason, preview)
    raise ValueError(GENERIC_ERROR)


def safe_redirect(target):
    if not isinstance(target, str):
        _refuse("non-string target", target)

    if len(target) > MAX_LENGTH:
        _refuse("target exceeds maximum length", target)

    if not target or any(c.isspace() or ord(c) < 0x20 or ord(c) == 0x7F for c in target):
        _refuse("whitespace or control characters", target)

    if "\\" in target:
        _refuse("backslash in target", target)

    try:
        parts = urlsplit(target)
    except ValueError:
        _refuse("unparseable target", target)

    if parts.scheme != "https":
        _refuse("scheme is not https", target)

    if not parts.netloc:
        _refuse("missing host", target)

    if "@" in parts.netloc or parts.username is not None or parts.password is not None:
        _refuse("userinfo present in netloc", target)

    try:
        port = parts.port
    except ValueError:
        _refuse("invalid port", target)

    if port not in ALLOWED_PORTS:
        _refuse("port not permitted", target)

    host = parts.hostname
    if not host or host not in ALLOWED_HOSTS:
        _refuse("host not in allow-list", target)

    return target