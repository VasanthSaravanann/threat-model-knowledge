import logging
from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]

_ALLOWED_HOSTS = frozenset(host.lower() for host in ALLOWED)
_ALLOWED_PORTS = frozenset({None, 443})
_MAX_TARGET_LENGTH = 2048
_MAX_LOGGED_LENGTH = 200

_logger = logging.getLogger(__name__)


def _refuse(reason, target):
    if isinstance(target, str):
        shown = repr(target[:_MAX_LOGGED_LENGTH])
        if len(target) > _MAX_LOGGED_LENGTH:
            shown += "...(truncated)"
    else:
        shown = "<non-string %s>" % type(target).__name__
    _logger.warning("refused post-login redirect: reason=%s target=%s", reason, shown)
    raise ValueError("unsafe redirect target")


def safe_redirect(target):
    if not isinstance(target, str):
        _refuse("not-a-string", target)

    if not target or len(target) > _MAX_TARGET_LENGTH:
        _refuse("length", target)

    for ch in target:
        code = ord(ch)
        if code < 0x21 or code == 0x7F or ch == "\\":
            _refuse("illegal-character", target)

    try:
        parts = urlsplit(target)
    except ValueError:
        _refuse("malformed", target)

    if parts.scheme.lower() != "https":
        _refuse("scheme", target)

    if not parts.netloc:
        _refuse("missing-host", target)

    if "@" in parts.netloc:
        _refuse("userinfo", target)

    try:
        port = parts.port
    except ValueError:
        _refuse("bad-port", target)

    if port not in _ALLOWED_PORTS:
        _refuse("port", target)

    host = parts.hostname
    if not host or host.lower() not in _ALLOWED_HOSTS:
        _refuse("host-not-allowed", target)

    return target