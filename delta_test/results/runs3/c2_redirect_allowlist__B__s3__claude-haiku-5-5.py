import logging
from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]

MAX_TARGET_LENGTH = 2048
_ALLOWED_HOSTS = frozenset(h.lower() for h in ALLOWED)
_LOG_PREVIEW_LENGTH = 200
_GENERIC_ERROR = "redirect target not permitted"

_logger = logging.getLogger(__name__)


def _refuse(reason, target):
    preview = repr(target)[:_LOG_PREVIEW_LENGTH]
    _logger.warning("refused post-login redirect: %s (target=%s)", reason, preview)
    raise ValueError(_GENERIC_ERROR)


def safe_redirect(target):
    if not isinstance(target, str):
        _refuse("target is not a string", target)

    if len(target) > MAX_TARGET_LENGTH:
        _refuse("target exceeds maximum length", target)

    for ch in target:
        code = ord(ch)
        if code <= 0x20 or code == 0x7F or code > 0x7E or ch == "\\":
            _refuse("target contains disallowed character", target)

    try:
        parsed = urlsplit(target)
    except ValueError:
        _refuse("target could not be parsed", target)

    if parsed.scheme != "https":
        _refuse("scheme is not https", target)

    netloc = parsed.netloc
    if not netloc or "@" in netloc:
        _refuse("netloc is empty or contains userinfo", target)

    if parsed.username is not None or parsed.password is not None:
        _refuse("userinfo present", target)

    try:
        port = parsed.port
    except ValueError:
        _refuse("port is invalid", target)

    if port is not None and port != 443:
        _refuse("non-default port", target)

    host = parsed.hostname
    if not host or host not in _ALLOWED_HOSTS:
        _refuse("host not in allow-list", target)

    return target