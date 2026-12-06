import logging
from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]

_ALLOWED_HOSTS = frozenset(ALLOWED)
_MAX_TARGET_LENGTH = 2048
_ALLOWED_PORTS = (None, 443)
_GENERIC_ERROR = "redirect target is not permitted"

logger = logging.getLogger(__name__)


def _refuse(reason, target):
    # Log the refusal for auditing. Truncate and escape the target so that
    # attacker-controlled input cannot flood or forge log entries.
    preview = repr(target[:200]) if isinstance(target, str) else repr(type(target))
    logger.warning("Refused post-login redirect: %s (target=%s)", reason, preview)
    raise ValueError(_GENERIC_ERROR)


def safe_redirect(target):
    if not isinstance(target, str):
        _refuse("non-string target", target)

    # Bound the input before any parsing to prevent resource exhaustion.
    if len(target) == 0 or len(target) > _MAX_TARGET_LENGTH:
        _refuse("target empty or too long", target)

    # Reject control characters, whitespace, and backslashes, which browsers
    # and parsers may normalize differently.
    for ch in target:
        if ord(ch) <= 0x20 or ord(ch) == 0x7F or ch == "\\":
            _refuse("illegal character in target", target)

    try:
        parts = urlsplit(target)
    except ValueError:
        _refuse("unparseable target", target)

    # Downgrade protection: only https is accepted.
    if parts.scheme != "https":
        _refuse("scheme is not https", target)

    # Reject userinfo entirely, which blocks host-spoofing such as
    # app.example.com@evil.com.
    if "@" in parts.netloc or parts.username is not None or parts.password is not None:
        _refuse("userinfo present in netloc", target)

    try:
        port = parts.port
    except ValueError:
        _refuse("invalid port", target)

    if port not in _ALLOWED_PORTS:
        _refuse("port not permitted", target)

    host = parts.hostname
    if not host:
        _refuse("missing host", target)

    # Exact, case-normalized host match against the allow-list.
    if host not in _ALLOWED_HOSTS:
        _refuse("host not in allow-list", target)

    return target